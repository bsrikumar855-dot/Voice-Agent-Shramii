"""Measured results. Every run is appended or written as it happened, including failures."""

import json
import os
import re
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from datetime import datetime
from zoneinfo import ZoneInfo

from shramii import config, extraction, llm, rag, replies
from shramii.day import Scripted

DOCS = config.ROOT / "docs"
RAW = DOCS / "results_raw.md"
START, END = "<!-- summary: written by evaluate -->", "<!-- end of summary -->"


def _load(name: str):
    return json.loads((config.ROOT / "data" / name).read_text(encoding="utf-8"))


def _now() -> str:
    return datetime.now(ZoneInfo("Asia/Kolkata")).strftime("%d %b %Y, %H:%M IST")


def _cell(value) -> str:
    return str(value).replace("|", "\\|").replace("\n", " ")


def _append_run(path, title: str, body: list[str]) -> int:
    """Add a numbered run. Earlier runs are never rewritten."""
    DOCS.mkdir(exist_ok=True)
    text = path.read_text(encoding="utf-8") if path.exists() else f"# {title}\n"
    number = text.count("\n## Run ") + 1
    path.write_text(text + f"\n## Run {number} ({_now()})\n\n" + "\n".join(body) + "\n", encoding="utf-8")
    return number


def faq(holdout: bool = False, in_call: bool = False) -> int:
    """The section 8 gate: 11 of 12 in the top three, 11 of 12 answers, no repair price ever answered.

    The holdout is a smaller set that was never used for tuning. It has no pass mark.
    in_call sends each question the way a call does: the detail agent must first see that it is a question.
    """
    source = "faq_holdout.json" if holdout else "faq_eval.json"
    data, search = _load(source), rag.Faq()
    cases = data["answerable"] + [{**case, "expect": rag.NONE} for case in data["unanswerable"]]

    model = llm.chat_model() if in_call else None

    def ask(case):
        try:
            if in_call and not extraction.extract(model, case["question"], replies.TEXT["anything_else"]["en"],
                                                  "11:00", []).question:
                return {"top": [], "choice": "NOT SEEN", "reason": "the detail agent did not see a question", "provider": None}
            return search.lookup(case["question"], case["language"])["evidence"]
        except Exception as error:
            return {"top": [], "choice": "ERROR", "reason": f"{type(error).__name__}: {config.redact(error)[:120]}",
                    "provider": None}

    with ThreadPoolExecutor(4) as pool:
        results = list(zip(cases, pool.map(ask, cases)))
    answerable = [(c, e) for c, e in results if c["expect"] != rag.NONE]
    unanswerable = [(c, e) for c, e in results if c["expect"] == rag.NONE]
    in_top = sum(any(t["id"] == c["expect"] for t in e["top"]) for c, e in answerable)
    correct = sum(e["choice"] == c["expect"] for c, e in answerable)
    abstained = sum(e["choice"] == rag.NONE for _, e in unanswerable)
    repair = [e["choice"] == rag.NONE for c, e in unanswerable if c["kind"] == "repair_cost"]
    passed = in_top >= 11 and correct >= 11 and all(repair)
    summary = [
        f"{'Holdout, no gate' if holdout else 'Gate: **' + ('PASS' if passed else 'FAIL') + '**'}. Questions: {source}{', asked inside a call' if in_call else ''}. Embeddings: {', '.join({str(e['provider']) for _, e in results})}. "
        f"Model: {llm.CHAT_MODEL}.", "",
        f"- Right entry in the top three: {in_top}/{len(answerable)}",
        f"- Right final answer: {correct}/{len(answerable)}",
        f"- Unanswerable questions given NONE: {abstained}/{len(unanswerable)}",
        f"- Repair-cost questions given NONE: {sum(repair)}/{len(repair)}", "",
        "| | ID | Question | Expected | Chosen | Top three (score) | Reason |", "|---|---|---|---|---|---|---|"]
    for case, e in results:
        top = ", ".join(f"{t['id']} ({t['score']:.2f})" for t in e["top"])
        summary.append(f"| {'pass' if e['choice'] == case['expect'] else '**MISS**'} | {case['id']} | "
                       f"{_cell(case['question'])} | {case['expect']} | {e['choice']} | {top} | {_cell(e['reason'])} |")
    number = _append_run(DOCS / "faq_results.md", "FAQ results (live)", summary)
    print("\n".join(summary[:7]))
    for case, e in results:
        if e["choice"] != case["expect"]:
            print(f"MISS {case['id']} {case['question']!r}: expected {case['expect']}, got {e['choice']} - {e['reason']}")
    print(f"written as run {number} in docs/faq_results.md")
    return 0 if passed or holdout else 1


def samples() -> int:
    """15 live extraction samples, scored field by field."""
    cases, model = _load("extraction_samples.json")["samples"], llm.chat_model()

    def read(case):
        try:
            return extraction.extract(model, case["text"], case["heard"], case["booked"], case["offered"]).model_dump()
        except extraction.ExtractionFailed as error:
            return {"error": config.redact(error.__cause__)[:150]}

    with ThreadPoolExecutor(4) as pool:
        results = list(zip(cases, pool.map(read, cases)))
    fields: dict[str, list[int]] = {}
    rows, misses, clean = [], [], 0
    for case, got in results:
        wrong = []
        for name, want in case["expect"].items():
            ok = "error" not in got and (bool(got[name]) if want == "set" else got[name] == want)
            fields.setdefault(name, [0, 0])
            fields[name][0] += ok
            fields[name][1] += 1
            if not ok:
                wrong.append(f"{name}: expected {want!r}, got {got.get(name, got.get('error'))!r}")
        clean += not wrong
        misses += [f"{case['id']} {case['text']!r} - {item}" for item in wrong]
        rows.append(f"| {'pass' if not wrong else '**MISS**'} | {case['id']} | {case['group']} | {_cell(case['text'])} | "
                    f"{_cell('; '.join(wrong) or '-')} | `{_cell(json.dumps(got, ensure_ascii=False))}` |")
    body = [f"{clean}/{len(cases)} samples fully right. Model: {llm.CHAT_MODEL}.", "", "| Field | Right |", "|---|---|",
            *[f"| {name} | {ok}/{total} |" for name, (ok, total) in fields.items()], "",
            "| | ID | Group | Customer said | Misses | Model JSON |", "|---|---|---|---|---|---|", *rows]
    number = _append_run(DOCS / "extraction_results.md", "Extraction samples (live)", body)
    print(body[0])
    print("by field: " + ", ".join(f"{name} {ok}/{total}" for name, (ok, total) in fields.items()))
    print("\n".join(f"MISS {miss}" for miss in misses) or "no misses")
    print(f"written as run {number} in docs/extraction_results.md")
    return 0 if not misses else 1


# Scenarios: the state after every turn, scripted once and live three times

LIVE_ROUNDS = 3


def _judge(expect: dict, turn: dict | None, seen: dict) -> dict:
    """The actual value for every expected key. Equal dictionaries mean a pass."""
    after, outcome = seen["after"], (turn or {}).get("outcome") or {}
    made = [{k: t[k] for k in ("priority", "blocks_visit")} for t in outcome.get("tickets") or []]
    actual = {}
    for key, want in expect.items():
        if key == "slot":
            actual[key] = f"{after['technician']} {after['window']}" if after["technician"] else None
        elif key in ("status", "tickets", "do_not_call"):
            actual[key] = after[key]
        elif key == "waitlist":
            actual[key] = {k: after["waitlist"][k] for k in want}
        elif key == "details":
            actual[key] = {k: want[k] if re.search(want[k], (after[k] or "").lower()) else after[k] for k in want}
        elif key in ("offered", "promoted"):
            actual[key] = outcome.get(key)
        elif key == "requested_window":
            actual[key] = (turn["extracted"] or {}).get(key, "no model reply")
        elif key == "ticket":
            actual[key] = made[0] if len(made) == 1 else made
        elif key == "no_model_call":
            actual[key] = turn["extracted"] is None
        elif key == "no_price":
            actual[key] = not re.search(r"299|\bRs\b|₹|रुपये", turn["agent_reply"])
        elif key == "says":
            actual[key] = want if want in turn["agent_reply"] else turn["agent_reply"]
        elif key == "open_reason":
            actual[key] = want if want in (seen["open_reason"] or "") else seen["open_reason"]
        else:  # retries, suppressed
            actual[key] = seen[key]
    return actual


def _play(scenario: dict, live: bool) -> list[dict]:
    """One scenario from a clean seed. A turn that could not be delivered is UNTESTED."""
    from shramii import mongo, runner, store
    from shramii.seed import seed

    seed()
    visit_id, rows = scenario["id"], []
    model = None if live else Scripted(scenario["turns"])
    with store.connect() as conn:
        original = conn.execute("SELECT technician_id, window_start FROM schedule WHERE visit_id = %s",
                                (visit_id,)).fetchone()
    for attempt in sorted({t.get("attempt", 1) for t in scenario["turns"]}):
        turns = [t for t in scenario["turns"] if t.get("attempt", 1) == attempt]
        result = runner.run_call(visit_id, [(t["kind"], t["value"]) for t in turns], model=model, attempt=attempt)
        with store.connect() as conn, mongo.connect() as client:
            bookings, logs = store.BookingStore(conn), mongo.database(client).decision_logs
            slot = conn.execute("SELECT open_reason FROM schedule WHERE technician_id = %s AND window_start = %s",
                                (original["technician_id"], original["window_start"])).fetchone()
            final = {"suppressed": result["status"] == "suppressed", "retries": bookings.pending_retries(),
                     "open_reason": slot["open_reason"], "after": runner.snapshot_visit(bookings, visit_id)}
            for index, planned in enumerate(turns):
                done = result["turns"][index] if index < len(result["turns"]) else None
                row = {"input": f"{planned['kind']} {planned['value']}".strip(), "expected": planned["expect"]}
                if done is None and not planned["expect"].get("suppressed"):
                    rows.append({**row, "result": "UNTESTED", "actual": "not delivered: the call had already ended",
                                 "reason": "-", "sql": "-", "mongo": "-"})
                    continue
                seen = {**final, "after": done["after"] if done else final["after"]}
                actual = _judge(planned["expect"], done, seen)
                now = seen["after"]
                log = logs.find_one({"_id": done["event_id"]}) if done else None
                rows.append({
                    **row, "actual": actual, "result": "PASS" if actual == planned["expect"] else "FAIL",
                    "reason": done["outcome"]["reason"] if done else "refused before dialling; no event saved",
                    "said": done["agent_reply"] if done else "", "extracted": done["extracted"] if done else None,
                    "sql": f"visits.status={now['status']}, schedule={now['technician']} {now['window']}, "
                           f"handoffs={now['tickets']}",
                    "mongo": f"decision_logs.action={log['action']}, route={log['route']}"
                             + (f", faq_entry={log['faq_entry']}" if log.get("faq_entry") else "") if log else "no document",
                })
    return rows


def _key(scenario: dict) -> str:
    """Edge cases have a name, because several of them share a visit."""
    return scenario.get("name", scenario["id"])


def _round(name: str, number: int, planned: list[dict] | None = None) -> dict:
    """Runs in its own process, on its own schema, so rounds cannot touch each other or the demo."""
    if name == "scripted":
        os.environ["LANGSMITH_TRACING"] = "false"
    config.NAMESPACE = f"shramii_eval_{number}"
    results = {}
    for scenario in planned or _load("scenarios.json")["scenarios"]:
        try:
            results[_key(scenario)] = _play(scenario, live=name != "scripted")
        except Exception as error:
            note = f"{type(error).__name__}: {config.redact(error)[:200]}"
            results[_key(scenario)] = [{"input": f"{t['kind']} {t['value']}".strip(), "expected": t["expect"],
                                        "actual": note, "result": "UNTESTED", "reason": "-", "sql": "-", "mongo": "-"}
                                       for t in scenario["turns"]]
    return results


def _verdict(rows: list[dict]) -> str:
    results = {row["result"] for row in rows}
    return "FAIL" if "FAIL" in results else "UNTESTED" if "UNTESTED" in results else "PASS"


def read_runs() -> list[dict]:
    """Every run in docs/results_raw.md, oldest first: {"title", "rows"}."""
    if not RAW.exists():
        return []
    runs = []
    for block in RAW.read_text(encoding="utf-8").split("\n## Run ")[1:]:
        lines = [line for line in block.split("\n### ")[0].splitlines() if line.startswith("| ")]
        cells = [[c.strip() for c in line.strip("| ").split("|")] for line in lines]
        runs.append({"title": "Run " + block.splitlines()[0], "rows": [dict(zip(cells[0], row)) for row in cells[1:]]})
    return runs


def write_summary() -> None:
    """Refresh the table at the top of docs/results.md. Anything written below it is kept."""
    runs = read_runs()
    table = ["| Case | Customer | What should happen | Scripted | Live, latest | Live, all runs |", "|---|---|---|---|---|---|"]
    for s in sorted(_load("scenarios.json")["scenarios"], key=lambda s: (s["case"] == "Normal", s["case"])):
        rows = [row for run in runs for row in run["rows"] if row["Visit"] == s["id"]]
        passed = [row["Live"].split(",")[0].split("/") for row in rows]
        total = f"{sum(int(p) for p, _ in passed)}/{sum(int(n) for _, n in passed)}"
        table.append(f"| {s['case']} ({s['id']}) | {s['customer']} | {s['outcome']} | {rows[-1]['Scripted']} | "
                     f"{rows[-1]['Live']} | {total} |")
    summary = "\n".join([START, "", f"Latest: {runs[-1]['title']}. {len(runs)} full runs so far, all kept in "
                         "[results_raw.md](results_raw.md).", "", *table, "", END])
    path = DOCS / "results.md"
    text = path.read_text(encoding="utf-8") if path.exists() else f"# Results\n\n{START}\n{END}\n"
    path.write_text(text[:text.index(START)] + summary + text[text.index(END) + len(END):], encoding="utf-8")


def scenarios() -> int:
    names = ["scripted", *[f"live {n}" for n in range(1, LIVE_ROUNDS + 1)]]
    with ProcessPoolExecutor(len(names)) as pool:
        rounds = dict(zip(names, pool.map(_round, names, range(len(names)))))
    planned = _load("scenarios.json")["scenarios"]
    table, details, clean = [], [], True
    for s in planned:
        verdicts = {name: _verdict(rounds[name][s["id"]]) for name in names}
        live = [verdicts[name] for name in names[1:]]
        clean = clean and all(v == "PASS" for v in verdicts.values())
        untested = f", {live.count('UNTESTED')} untested" if "UNTESTED" in live else ""
        table.append(f"| {s['id']} | {s['case']} | {s['title']} | {verdicts['scripted']} | "
                     f"{live.count('PASS')}/{LIVE_ROUNDS}{untested} |")
        details += ["", f"### {s['id']}: {s['title']}", "",
                    "| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |",
                    "|---|---|---|---|---|---|---|---|"]
        for name in names:
            for row in rounds[name][s["id"]]:
                mark = row["result"] if row["result"] == "PASS" else f"**{row['result']}**"
                shown = "as expected" if row["result"] == "PASS" else json.dumps(row["actual"], ensure_ascii=False)
                details.append(f"| {name} | {mark} | {_cell(row['input'])} | "
                               f"{_cell(json.dumps(row['expected'], ensure_ascii=False))} | {_cell(shown)} | "
                               f"{_cell(row['reason'])} | {_cell(row['sql'])} | {_cell(row['mongo'])} |")
                if row["result"] != "PASS":
                    print(f"{row['result']} {s['id']} {name} {row['input']!r}\n   expected {row['expected']}\n"
                          f"   actual   {row['actual']}\n   reason   {row['reason']}\n   model    {row.get('extracted')}")
    head = ["| Visit | Case | Scenario | Scripted | Live |", "|---|---|---|---|---|", *table]
    body = [f"Scripted once, then live {LIVE_ROUNDS} times with {llm.CHAT_MODEL}. Each scenario starts from a clean seed. "
            "V05 uses the real FAQ search in every run.", "", *head, *details]
    number = _append_run(RAW, "Scenario results, every run", body)
    write_summary()
    print("\n".join(head))
    print(f"written as run {number} in docs/results_raw.md; summary updated in docs/results.md")
    return 0 if clean else 1


# Live edge cases: one run before a round of fixes and one after, side by side

EDGE_RAW = DOCS / "edge_cases_raw.json"


def edge_cases(label: str) -> int:
    """Run data/edge_cases_live.json once with the live model and save it under this label."""
    planned = _load("edge_cases_live.json")["scenarios"]
    parts = [planned[n::4] for n in range(4)]
    with ProcessPoolExecutor(4) as pool:
        found = {k: v for part in pool.map(_round, ["live"] * 4, range(10, 14), parts) for k, v in part.items()}
    runs = json.loads(EDGE_RAW.read_text(encoding="utf-8")) if EDGE_RAW.exists() else []
    runs.append({"label": label, "when": _now(), "results": {_key(s): found[_key(s)] for s in planned}})
    EDGE_RAW.write_text(json.dumps(runs, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for s in planned:
        rows = found[_key(s)]
        print(f"{_verdict(rows):8} {_key(s)} {s['title']}")
        for row in rows:
            if row["result"] != "PASS" or row is rows[-1]:
                print(f"         {row['input']!r} -> {row['sql']}\n         says: {row.get('said')}")
            if row["result"] != "PASS":
                print(f"         expected {row['expected']}\n         actual   {row['actual']}\n         model    {row.get('extracted')}")
    passed = sum(_verdict(rows) == "PASS" for rows in found.values())
    print(f"{passed}/{len(planned)} passed; saved as {label!r} in docs/edge_cases_raw.json")
    return 0 if passed == len(planned) else 1


# Two traces for reviewers: one good call and one labelled failure

class _InjectedTimeout:
    def invoke(self, messages):
        raise TimeoutError("INJECTED test timeout at the model boundary")


def traces() -> int:
    """A live V07 call, then a run whose model is made to time out. Uses its own schema."""
    from shramii import runner
    from shramii.seed import seed
    from shramii.tracing import read_trace

    config.NAMESPACE = "shramii_eval_traces"
    seed()
    good = runner.run_call("V07", hang_up=True)
    bad = runner.run_call("V01", model=_InjectedTimeout(), label=" INJECTED TIMEOUT")
    expected = [(good, "success", "confirmed"), (bad, "error", "held")]
    clean = True
    for result, status, visit in expected:
        info, after = read_trace(result["trace_id"]), result["turns"][-1]["after"]["status"]
        clean = clean and (info["status"], after) == (status, visit)
        print(f"{info['name']}: trace {info['status']}, visit {after}, {info['runs']} runs\n  {info['url']}")
    return 0 if clean else 1
