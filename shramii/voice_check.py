"""Live voice check: another Sarvam voice plays the customer, we listen, and the rules and the AI read what was heard."""

import json
import re
import time
from collections import Counter

from shramii import config, extraction, guardrails, llm, replies, voice, words
from shramii.evaluate import DOCS, _append_run, _cell

CUSTOMER = "priya"  # not the agent's voice
MUST_PASS = ("danger", "opt-out", "yes", "no", "what?")
# What the agent had just said, so that the AI reads each line in its place
ASKED = {"details": ["ask_details"], "landmark": ["ask_landmark_and_time"], "time": ["offer_time"], "cancel": ["anything_else"],
         "yes": ["check_cancel"], "no": ["check_cancel"], "what?": ["check_cancel"]}
VOICES = ("rahul", "kavitha", "vijay", "neha", "ratan", "shreya", "gokul", "ishita", "mani", "simran")
CANCEL_WORDS = (("Cancel", "en"), ("कैंसिल", "hi"), ("கேன்சல்", "ta"))
NOT_AN_ANSWER = (("Huh?", "en", "hi"), ("Hah?", "en", "hi"))  # said, its language, the call's language
ASKS_TO_CANCEL = {"en": "I want to cancel my visit", "hi": "मुझे विज़िट कैंसिल करनी है", "ta": "எனக்கு விசிட் கேன்சல் பண்ணணும்"}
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


def _one_answer(sound: bytes, language: str) -> dict:
    """A fresh day on the real dashboard: V04 asks to cancel, then this recording goes in through the microphone."""
    from streamlit.testing.v1 import AppTest

    from shramii import runner, seed, store

    seed.seed()
    page = AppTest.from_file(str(config.ROOT / "app.py"), default_timeout=90).run()
    page.toggle(key="voice").set_value(True)
    page.selectbox(key="language").select(language)
    page.selectbox(key="visit").select("V04").run()
    next(b for b in page.button if b.label == "Start call").click().run()
    page.text_input[0].input(ASKS_TO_CANCEL[language])
    next(b for b in page.button if b.label == "Send").click().run()
    with store.connect() as conn:
        asked = runner.snapshot_visit(store.BookingStore(conn), "V04")["status"]
        before = conn.execute("SELECT count(*) AS n FROM call_responses").fetchone()["n"]
    pending = _open_question(page)
    if asked != "booked" or pending != "check":
        raise RuntimeError(f"the cancel question was not asked: {asked}, {pending}")
    page.audio_input[0].set_value(("speech.wav", sound, "audio/wav")).run()
    if page.exception:
        raise RuntimeError(page.exception[0].value)
    with store.connect() as conn:
        status = runner.snapshot_visit(store.BookingStore(conn), "V04")["status"]
        turns = conn.execute("SELECT value FROM call_responses ORDER BY received_at, event_id").fetchall()[before:]
    note = next((w.value for w in page.warning), "")
    heard = turns[0]["value"] if turns else note.split(". ")[0].removeprefix("Heard: ") if note.startswith("Heard: ") else ""
    return {"status": status, "heard": heard, "asked_again": note.startswith("Heard: "), "used_a_turn": bool(turns)}


def _open_question(page) -> str | None:
    from shramii import views

    return views.conversation(page.session_state["call"]["thread_id"])[-1]["outcome"]["pending"]


def _written(texts: list[str]) -> str:
    return ", ".join(f"{_cell(text or '(not heard)')} x{n}" for text, n in Counter(texts).most_common())


def after_the_cancel_question() -> int:
    """Ten voices each. The words must be understood, and a puzzled sound must never cancel."""
    config.require("SARVAM_API_KEY")
    config.NAMESPACE = "shramii_eval_voice"
    body = ["The agent had just asked \"Do you want to cancel?\". Ten voices each.", "",
            "**A puzzled sound, through the whole voice path:** the real dashboard, microphone, Sarvam, rules and AI, in a Hindi call",
            "with V04.", "", "| Said | Cancelled | Asked for the word, no turn used | On hold for a person | Still booked | Written as |",
            "|---|---|---|---|---|---|"]
    never, failed = 0, 0
    for said, spoken_in, language in NOT_AN_ANSWER:
        results = []
        for speaker in VOICES:
            try:
                results.append(_one_answer(voice.speak(said, spoken_in, speaker), language))
            except Exception as error:
                failed += 1
                print(f"ERROR {said} {speaker}: {type(error).__name__}", flush=True)
        ended = Counter(r["status"] for r in results)
        never += ended["cancelled"]
        body.append(f"| {said} | **{ended['cancelled']}/{len(results)}** | {sum(r['asked_again'] for r in results)} | {ended['held']} | "
                    f"{ended['booked']} | {_written([r['heard'] for r in results])} |")
        print(body[-1], flush=True)
    body += ["", "**The word itself:** spoken, written down by Sarvam and read by the rules.", "",
             "| Said | Understood as cancel | Written as |", "|---|---|---|"]
    for said, language in CANCEL_WORDS:
        heard = [voice.listen(voice.speak(said, language, speaker)) for speaker in VOICES]
        body.append(f"| {said} | **{sum(words.is_only_cancel(text) for text in heard)}/{len(heard)}** | {_written(heard)} |")
        print(body[-1], flush=True)
    if failed:
        body += ["", f"{failed} answers could not be measured."]
    number = _append_run(DOCS / "voice_results.md", "Voice check (live)", body)
    print(f"written as run {number} in docs/voice_results.md")
    return 1 if never or failed else 0
