"""The full mock day: every call in order, then one closing pass."""

import json

from shramii import config, mongo, runner, seed, store, views
from shramii.models import CustomerReply

EMPTY = dict(intent="unclear", appliance=None, problem=None, landmark=None, time_phrase=None, requested_window=None,
             other_day=None, question=None, urgent=False, opt_out=False, language="hinglish")

# SPEC.md section 9, the schedule at the end of the day.
EXPECTED = {
    "Asha": {"09:00": "V01 confirmed", "11:00": "W01 confirmed", "14:00": "W03 confirmed", "16:00": "open"},
    "Bala": {"09:00": "V02 held", "11:00": "V05 confirmed", "14:00": "V08 confirmed", "16:00": "V07 confirmed"},
    "Dev": {"09:00": "V03 held", "11:00": "V06 held", "14:00": "V09 held", "16:00": "open"},
}


class Scripted:
    """Stands in for the model: returns a scenario's planned replies in order."""

    def __init__(self, turns: list[dict]):
        self.replies = [t["model"] for t in turns if t.get("model")]

    def invoke(self, messages):
        return CustomerReply(**{**EMPTY, **self.replies.pop(0)})


class ScriptedFaq:
    """Stands in for the FAQ search. The day's only question has no FAQ answer."""

    def lookup(self, question: str, language: str) -> dict:
        return {"answer": None, "evidence": {"question": question, "top": [], "choice": "NONE", "reason": "scripted"}}


def _scenarios() -> dict[str, list[dict]]:
    data = json.loads((config.ROOT / "data" / "scenarios.json").read_text(encoding="utf-8"))
    return {s["id"]: s["turns"] for s in data["scenarios"]}


def place_all_calls(live: bool = False) -> list[dict]:
    """V01 to V10, then permitted retries, then promoted customers. Each call has its own thread
    and trace, so one that is paused for a person does not block the next."""
    planned, calls = _scenarios(), []

    def call(visit_id: str, attempt: int) -> None:
        turns = [t for t in planned.get(visit_id, []) if t.get("attempt", 1) == attempt]
        script = [(t["kind"], t["value"]) for t in turns] or [("key", "1")]  # promoted: details are on file
        result = runner.run_call(visit_id, script, attempt=attempt, hang_up=True,
                                 model=None if live else Scripted(turns), faq=None if live else ScriptedFaq())
        calls.append({"visit_id": visit_id, "attempt": attempt, **result})

    with store.connect() as conn:
        bookings = store.BookingStore(conn)
        for visit_id in sorted(planned):
            call(visit_id, 1)
        for visit_id in bookings.pending_retries():
            call(visit_id, bookings.last_attempt(visit_id) + 1)
        for row in conn.execute("SELECT visit_id FROM waitlist WHERE status = 'promoted' ORDER BY position").fetchall():
            call(row["visit_id"], 1)
    return calls


def finalize_day() -> dict:
    """Hold every visit nobody confirmed, write the missing reasons and report. Safe to run twice."""
    held_now = []
    with store.connect() as conn, mongo.connect() as client:
        bookings = store.BookingStore(conn)
        run = bookings.demo_run()
        booked = conn.execute("SELECT visit_id FROM visits WHERE status = 'booked' ORDER BY visit_id").fetchall()
        for visit_id in (row["visit_id"] for row in booked):
            attempt = bookings.last_attempt(visit_id)
            reason = (f"{visit_id} was called but not confirmed by the end of the day." if attempt
                      else f"{visit_id} was never called.")
            event_id = f"{run['run_id']}:{visit_id}:finalize:{bookings.finalize_count(visit_id) + 1}"
            bookings.save_event(event_id, visit_id, 0, "finalize", "")
            bookings.commit_event(event_id, visit_id, {
                "action": "hold", "reason_code": "not_confirmed", "reason": reason, "change": "hold", "say": [],
                "priority": "normal", "blocks_visit": True,
                "tickets": [{"reason_code": "not_confirmed", "reason": reason, "priority": "normal",
                             "blocks_visit": True}],
            }, {"kind": "finalize", "node": "finalize_day",
                "thread_id": f"{run['run_id']}:{visit_id}:{attempt}" if attempt else None})
            held_now.append(visit_id)
        bookings.write_day_reasons(run["service_date"])
        mongo.send_outbox(conn, mongo.database(client))
        return {"held_now": held_now, **views.report(conn)}


def run_day(live: bool = False) -> dict:
    """Reset the demo, place every call and close the day."""
    seed.seed()
    calls = place_all_calls(live)
    return {"calls": calls, **finalize_day()}


def compare(report: dict) -> list[str]:
    """Every slot that differs from SPEC.md section 9."""
    return [f"{technician} {window}: expected {want}, got {report['grid'][technician][window]}"
            for technician, row in EXPECTED.items() for window, want in row.items()
            if report["grid"][technician][window] != want]
