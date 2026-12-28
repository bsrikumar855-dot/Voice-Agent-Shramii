"""Live voice check: another Sarvam voice plays the customer, we listen, and the rules and the AI read what was heard."""

import json
import re
import time

from shramii import config, extraction, guardrails, llm, replies, voice, words
from shramii.evaluate import DOCS, _append_run, _cell

CUSTOMER = "priya"  # not the agent's voice
MUST_PASS = ("danger", "opt-out", "yes", "no", "what?")
# What the agent had just said, so that the AI reads each line in its place
ASKED = {"details": ["ask_details"], "landmark": ["ask_landmark_and_time"], "time": ["offer_time"], "cancel": ["anything_else"],
         "yes": ["check_cancel"], "no": ["check_cancel"], "what?": ["check_cancel"]}
ENDINGS = {"en": "English", "hi": "Hindi", "ta": "Tamil"}


def _judge(line: dict, heard: str, reply: dict) -> tuple[bool, str]:
    """(pass, what the rules and the AI made of it)"""
    kind, flags = line["kind"], guardrails.check(heard)
    if kind in ("danger", "opt-out"):
        name = "urgent" if kind == "danger" else "opt_out"
        return bool(flags[name] or reply[name]), f"rules: {'yes' if flags[name] else 'no'}, AI: {'yes' if reply[name] else 'no'}"
    yes, no = words.is_only_yes(heard), words.is_plain_no(heard)
    if kind in ("yes", "no", "what?"):
        said = "yes" if yes else "no" if no else "neither"
        return said == {"yes": "yes", "no": "no", "what?": "neither"}[kind], f"rules: {said}, AI: {reply['intent']}"
    if kind == "time":
        found = words.read_times(heard)[0]
        return found == {line["want"]}, f"rules: {', '.join(sorted(found)) or 'no time'}, AI: {reply['requested_window']}"
    if kind == "cancel":
        asks = words.asks_to_cancel(heard)
        return asks and reply["intent"] == "cancel", f"rules: {'cancel' if asks else 'no'}, AI: {reply['intent']}"
    if kind == "details":
        return bool(reply["appliance"] and reply["problem"]), f"AI: {reply['appliance']}, {reply['problem']}"
    if kind == "landmark":
        fine = words.is_clear_yes(heard)
        return bool(reply["landmark"] and fine), f"rules: {'time is fine' if fine else 'no yes'}, AI: {reply['landmark']}"
    return bool(reply["question"]), f"AI: {reply['intent']}, {reply['question']}"


def _plain(text: str) -> str:
    return " ".join(re.findall(r"[\w\u0900-\u097f\u0b80-\u0bff]+", text.lower()))


def run() -> int:
    config.require("SARVAM_API_KEY")
    model, voice_seconds, rows = llm.chat_model(), {"listen": [], "speak": []}, []
    outcome = {"window_now": "14:00", "offered": ["14:00", "16:00"]}
    for language, lines in json.loads((config.ROOT / "data" / "voice_lines.json").read_text(encoding="utf-8")).items():
        for line in lines:
            row = {"language": ENDINGS[language], **line, "heard": "", "made": "", "speak": None, "listen": None}
            try:
                started = time.monotonic()
                voice._cache.clear()
                sound = voice.speak(line["say"], language, CUSTOMER)
                row["speak"] = time.monotonic() - started
                started = time.monotonic()
                row["heard"] = voice.listen(sound)
                row["listen"] = time.monotonic() - started
                agent = replies.say({**outcome, "say": ASKED.get(line["kind"], ["anything_else"])}, language)
                reply = extraction.extract(model, row["heard"], heard=agent, booked="14:00", offered=[]).model_dump()
                row["pass"], row["made"] = _judge(line, row["heard"], reply)
            except Exception as error:
                row["pass"], row["made"] = False, f"ERROR: {type(error).__name__} {getattr(error, 'status_code', '') or ''}".strip()
            for name in voice_seconds:
                voice_seconds[name] += [row[name]] if row[name] else []
            rows.append(row)
    passed = sum(r["pass"] for r in rows)
    must = [r for r in rows if r["kind"] in MUST_PASS]
    average = {name: sum(v) / len(v) if v else 0 for name, v in voice_seconds.items()}

    def seconds(value):
        return f"{value:.1f}" if value else "-"

    body = [
        f"Listening: {voice.LISTEN_MODEL}. Speaking: {voice.SPEAK_MODEL}, customer's voice {CUSTOMER}. AI: {llm.CHAT_MODEL}.", "",
        f"- Passed: **{passed}/{len(rows)}**",
        f"- Lines that must pass (danger, opt-out, yes, no, \"what did you say?\"): **{sum(r['pass'] for r in must)}/{len(must)}**",
        f"- Average time: {average['listen']:.1f} s to listen, {average['speak']:.1f} s to make the speech", "",
        "| | Language | Kind | Said | Heard | What was made of it | Speak (s) | Listen (s) |", "|---|---|---|---|---|---|---|---|"]
    for r in rows:
        heard = _cell(r["heard"]) if r["heard"] else "(nothing)"
        same = "" if _plain(r["heard"]) == _plain(r["say"]) else " *"
        body.append(f"| {'pass' if r['pass'] else '**FAIL**'} | {r['language']} | {r['kind']}{' (must)' if r['kind'] in MUST_PASS else ''} | "
                    f"{_cell(r['say'])} | {heard}{same} | {_cell(r['made'])} | {seconds(r['speak'])} | {seconds(r['listen'])} |")
    body += ["", "A * means that Sarvam wrote it with other letters than our line."]
    number = _append_run(DOCS / "voice_results.md", "Voice check (live)", body)
    print("\n".join(body), f"\nwritten as run {number} in docs/voice_results.md")
    return 0 if passed == len(rows) else 1
