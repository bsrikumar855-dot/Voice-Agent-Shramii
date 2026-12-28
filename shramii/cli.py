"""Command line: check, seed, demo, replay, tickets, resolve, retry-logs, day, schedule, faq-eval, extract-eval,
evaluate, traces, voice-check."""

import argparse
import json
import sys
from datetime import date

from shramii import config


def _state(snapshot: dict) -> str:
    slot = f"{snapshot['technician']} {snapshot['window']}" if snapshot["technician"] else "no slot"
    return f"status={snapshot['status']}, slot={slot}, tickets={snapshot['tickets']}"


def _expect(label: str, ok: bool) -> bool:
    print(f"  {'PASS' if ok else 'FAIL'}  {label}")
    return ok


def _v01_expectations(number: int, after: dict) -> bool:
    place = after["technician"] == "Asha" and after["window"] == "09:00" and after["tickets"] == 0
    if number == 1:
        return _expect("after key 1: still booked, Asha 09:00, no ticket", after["status"] == "booked" and place)
    ok = _expect("after details: confirmed, Asha 09:00, no ticket", after["status"] == "confirmed" and place)
    appliance, problem, landmark = (str(after[k] or "").lower() for k in ("appliance", "problem", "landmark"))
    return _expect("stored fridge, not cooling, near the temple",
                   ("fridge" in appliance or "refrigerator" in appliance)
                   and "cool" in problem and "temple" in landmark) and ok


def demo(visit_id: str) -> int:
    from shramii import mongo, runner, store
    from shramii.tracing import read_trace

    result = runner.run_call(visit_id)
    print(f"Thread {result['thread_id']}")
    if result["status"] == "out_of_date":
        print("This demo day is not tomorrow any more. Run: python -m shramii.cli seed")
        return 1
    if result["status"] == "suppressed":
        print("Suppressed: this customer asked not to be called. Nothing was saved.")
        return 0
    ok = result["status"] == "ok"
    for number, turn in enumerate(result["turns"], 1):
        print(f"\nTurn {number}: {turn['kind']} {turn['value']!r}  [event {turn['event_id']}]")
        outcome, after = turn["outcome"], turn["after"]
        if turn["replayed"]:
            print(f"  already processed, stored outcome: {outcome['action']} - {outcome['reason']}")
            continue
        if turn["extracted"]:
            print("  extracted: " + json.dumps(turn["extracted"], ensure_ascii=False))
        print(f"  decision: {outcome['action']} - {outcome['reason']}")
        print(f"  agent says: {turn['agent_reply']}")
        waiting = ", ".join(f"{k}={v}" for k, v in after["waitlist"].items())
        print(f"  state: {_state(after)} | offered={outcome['offered']} | {waiting}")
        if visit_id == "V01":
            ok = _v01_expectations(number, after) and ok

    with mongo.connect() as client:
        transcript = mongo.database(client).calls.find_one({"_id": result["thread_id"]})
    saved = bool(transcript) and len(transcript["turns"]) == len(result["turns"])
    ok = _expect(f"MongoDB transcript read back with {len(result['turns'])} turns", saved) and ok

    if result["trace_id"]:
        try:
            info = read_trace(result["trace_id"])
            print(f"\nLangSmith trace: {info['name']}, status {info['status']}, "
                  f"{info['runs']} runs, {info['root_runs']} root\n  {info['url']}")
        except RuntimeError as error:
            print(f"\nLangSmith trace: BLOCKED - {error}")
    else:
        print("\nLangSmith trace: BLOCKED - tracing is off")
    return 0 if ok else 1


def replay(visit_id: str) -> int:
    from shramii import runner

    before = runner.fingerprint()
    processed = [r for r in before["postgres.call_responses"] if r["visit_id"] == visit_id and r["processed_at"]]
    if len(processed) < len(runner.SCRIPTS[visit_id]):
        print(f"Nothing to replay. Run: python -m shramii.cli demo {visit_id}")
        return 1
    result = runner.run_call(visit_id)
    after = runner.fingerprint()
    for turn in result["turns"]:
        print(f"re-delivered {turn['event_id']}: already processed = {turn['replayed']}")
    for name in before:
        print(f"  {'unchanged' if before[name] == after[name] else 'CHANGED  '}  {name} ({len(after[name])} rows)")
    same = before == after and all(turn["replayed"] for turn in result["turns"])
    print("PASS  nothing changed" if same else "FAIL  replay changed something")
    return 0 if same else 1


def _table(rows: list[dict]) -> None:
    if not rows:
        return print("  none")
    widths = {k: max(len(k), *(len(str(r[k] or "-")) for r in rows)) for k in rows[0]}
    for row in [dict(zip(widths, widths)), *rows]:
        print("  " + "  ".join(str(row[k] or "-").ljust(w) for k, w in widths.items()).rstrip())


def schedule() -> int:
    from shramii import store, views

    with store.connect() as conn:
        rows = views.schedule(conn)
    print("Schedule by technician")
    _table([{k: r[k] for k in ("technician", "starts", "visit_id", "customer", "status", "reason")} for r in rows])
    print("\nSend a technician (confirmed visits only)")
    _table([{k: r[k] for k in ("technician", "starts", "visit_id", "customer", "landmark")}
            for r in rows if r["status"] == "confirmed"])
    return 0


def day(live: bool) -> int:
    from shramii import day as full_day

    report = full_day.run_day(live)
    print(f"{'Live model.' if live else 'Scripted model.'}\n")
    for call in report["calls"]:
        last = call["turns"][-1] if call["turns"] else None
        print(f"{call['visit_id']} attempt {call['attempt']}: {call['status']}, {len(call['turns'])} turns, "
              f"{_state(last['after']) if last else 'not dialled'}")
    print(f"\nClosed the day. Held because nobody confirmed them: {', '.join(report['held_now']) or 'none'}\n")
    schedule()
    for title, key in (("Every visit", "visits"), ("Open slots", "open_slots"), ("Waiting list", "waitlist")):
        print(f"\n{title}")
        _table(report[key])
    differences = full_day.compare(report)
    counts = ", ".join(f"{n} {name}" for name, n in report["counts"].items())
    print(f"\n{counts}")
    print("\n".join(f"  differs: {line}" for line in differences) or "PASS  matches SPEC section 9")
    return 1 if differences else 0


def tickets() -> int:
    from shramii import handoffs, store

    with store.connect() as conn:
        bookings = store.BookingStore(conn)
        for row in bookings.open_tickets():
            print(f"#{row['handoff_id']}  {row['priority']:6}  {row['visit_id']}  {row['reason']}"
                  f"  actions: {', '.join(handoffs.allowed_actions(row))}")
        print(f"calls to retry: {', '.join(bookings.pending_retries()) or 'none'}")
    return 0


def resolve(handoff_id: int, action: str) -> int:
    from shramii import runner

    result = runner.resolve(handoff_id, action)
    outcome = result["outcome"]
    print(f"{outcome['action']} - {outcome['reason']}")
    print(f"resumed a paused call: {result['resumed_graph']}")
    print(f"state: {_state(result['after'])}")
    return 0 if outcome["action"] != "ignored" else 1


def retry_logs() -> int:
    from shramii import mongo, store

    with store.connect() as conn, mongo.connect() as client:
        counts = mongo.send_outbox(conn, mongo.database(client))
    print(f"sent {counts['sent']}, still pending {counts['pending']}")
    return 1 if counts["pending"] else 0


def main(argv: list[str] | None = None) -> int:
    config.setup_console()
    parser = argparse.ArgumentParser(prog="python -m shramii.cli")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("check", help="PASS, FAIL or BLOCKED for each dependency")
    seed_cmd = commands.add_parser("seed", help="reset the mock day")
    seed_cmd.add_argument("--date", type=date.fromisoformat, help="service date, default tomorrow (IST)")
    for name in ("demo", "replay"):
        command = commands.add_parser(name)
        command.add_argument("visit_id", choices=["V01", "V02", "V04", "V07", "V08"])
    day_cmd = commands.add_parser("day", help="reset the demo, place every call, then close the day")
    day_cmd.add_argument("--live", action="store_true", help="use the real model and FAQ search")
    commands.add_parser("schedule", help="the schedule by technician, and confirmed visits only")
    commands.add_parser("tickets", help="open tickets and queued retries")
    resolve_cmd = commands.add_parser("resolve", help="a person's action on a ticket")
    resolve_cmd.add_argument("handoff_id", type=int)
    resolve_cmd.add_argument("action")
    commands.add_parser("retry-logs", help="send pending MongoDB records")
    faq_cmd = commands.add_parser("faq-eval", help="live FAQ gate, added to docs/faq_results.md")
    faq_cmd.add_argument("--in-call", action="store_true", help="send each question through the detail agent first")
    faq_cmd.add_argument("--holdout", action="store_true", help="the untuned question set")
    edge_cmd = commands.add_parser("edge-eval", help="live edge cases, saved in docs/edge_cases_raw.json")
    edge_cmd.add_argument("label", help="a name for this run, such as before or after")
    commands.add_parser("traces", help="two LangSmith traces: a live V07 call and a labelled timeout")
    voice_cmd = commands.add_parser("voice-check", help="speak each line of data/voice_lines.json and hear it, added to docs/voice_results.md")
    voice_cmd.add_argument("--cancel", action="store_true", help="only the answers to the cancel question, ten voices each, on the real dashboard")
    commands.add_parser("evaluate", help="scenarios scripted, then live 3 times, added to docs/results_raw.md")
    commands.add_parser("extract-eval", help="live extraction samples, added to docs/extraction_results.md")
    args = parser.parse_args(argv)

    try:
        if args.command == "check":
            from shramii.check import run_checks

            return run_checks()
        if args.command == "seed":
            from shramii.seed import seed

            info = seed(args.date)
            print(f"Seeded run {info['run_id']} for {info['service_date']}: 10 visits, 12 slots, "
                  "3 technicians, 4 waiting customers")
            if not info["mongo_reset"]:
                print("MongoDB was not reachable: old transcripts were not cleared")
            return 0
        if args.command == "demo":
            return demo(args.visit_id)
        if args.command == "replay":
            return replay(args.visit_id)
        if args.command == "day":
            return day(args.live)
        if args.command == "schedule":
            return schedule()
        if args.command == "tickets":
            return tickets()
        if args.command == "resolve":
            return resolve(args.handoff_id, args.action)
        if args.command == "voice-check":
            from shramii import voice_check

            return voice_check.after_the_cancel_question() if args.cancel else voice_check.run()
        if args.command in ("faq-eval", "extract-eval", "evaluate", "traces", "edge-eval"):
            from shramii import evaluate

            if args.command == "edge-eval":
                return evaluate.edge_cases(args.label)

            if args.command == "traces":
                return evaluate.traces()

            if args.command == "evaluate":
                return evaluate.scenarios()
            return evaluate.faq(args.holdout, args.in_call) if args.command == "faq-eval" else evaluate.samples()
        return retry_logs()
    except Exception as error:
        print(f"ERROR {type(error).__name__}: {config.redact(error)}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
