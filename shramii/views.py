"""Read-only queries for the dashboard and the command line. Nothing here changes a booking."""

import json
import re

import psycopg
from pymongo.errors import PyMongoError

from shramii import config, handoffs, mongo, store
from shramii.seed import GRID, TECHNICIANS, WINDOWS

SCHEDULE_SQL = """SELECT t.name AS technician, to_char(s.window_start,'HH24:MI') AS starts, s.visit_id, c.name AS customer,
       COALESCE(v.status,'open') AS status, v.landmark, COALESCE(v.reason, s.open_reason) AS reason
FROM schedule s JOIN technicians t USING (technician_id)
LEFT JOIN visits v ON v.visit_id = s.visit_id LEFT JOIN customers c ON c.customer_id = v.customer_id
WHERE s.service_date = (SELECT service_date FROM demo_run)
ORDER BY t.name, s.window_start"""
DOUBLE_CLICK_SECONDS = 1.0  # the dashboard ignores the same button pressed again this soon
HANDOFF_QUERY = 'db.decision_logs.find({route: "human"}, {visit_id: 1, reason: 1, priority: 1})'


LONGEST_CALL = [{"$addFields": {"n": {"$size": {"$objectToArray": "$turns"}}}}, {"$sort": {"n": -1, "_id": 1}},
                {"$limit": 1}, {"$project": {"n": 0}}]


def schedule(conn) -> list[dict]:
    return conn.execute(SCHEDULE_SQL).fetchall()


def grid(rows: list[dict]) -> dict[str, dict[str, str]]:
    """{"Asha": {"09:00": "V01 confirmed", "16:00": "open"}}"""
    cells: dict[str, dict[str, str]] = {}
    for row in rows:
        cells.setdefault(row["technician"], {})[row["starts"]] = (
            f"{row['visit_id']} {row['status']}" if row["visit_id"] else "open")
    return cells


def starting_grid() -> dict[str, dict[str, str]]:
    names = dict(TECHNICIANS)
    return {names[t]: {w: f"{v} booked" if v else "open" for w, v in zip(WINDOWS, visits)} for t, visits in GRID.items()}


def changed_slots(before: dict | None, after: dict) -> set[tuple[str, str]]:
    return {(name, window) for name, row in after.items() for window, now in row.items() if before and before[name][window] != now}


def changes(before: dict, after: dict) -> list[str]:
    return [f"{technician} {window}: {before[technician][window]} → {now}"
            for technician, row in after.items() for window, now in row.items() if before[technician][window] != now]


def report(conn) -> dict:
    """Schedule, counts, and one reason for every visit, open slot and waiting customer."""
    rows = schedule(conn)
    statuses = [row["status"] for row in rows]
    return {
        "service_date": conn.execute("SELECT service_date FROM demo_run").fetchone()["service_date"],
        "rows": rows, "grid": grid(rows),
        "counts": {name: statuses.count(name) for name in ("confirmed", "held", "open", "booked")},
        "visits": conn.execute("SELECT visit_id, status, reason FROM visits ORDER BY visit_id").fetchall(),
        "open_slots": [{k: r[k] for k in ("technician", "starts", "reason")} for r in rows if r["status"] == "open"],
        "waitlist": conn.execute(
            """SELECT waitlist_id, to_char(accepted_window, 'HH24:MI') AS accepts, status, reason
               FROM waitlist ORDER BY position""").fetchall(),
    }


def overview() -> dict:
    with store.connect() as conn:
        return report(conn)


def visits_to_call() -> dict[str, dict]:
    with store.connect() as conn:
        rows = conn.execute(
            """SELECT v.visit_id, v.status, c.name, to_char(s.window_start, 'HH24:MI') AS w FROM visits v
               JOIN customers c USING (customer_id) LEFT JOIN schedule s ON s.visit_id = v.visit_id
               ORDER BY v.visit_id""").fetchall()
    return {r["visit_id"]: {"name": r["name"], "window": r["w"], "status": r["status"]} for r in rows}


def conversation(thread_id: str) -> list[dict]:
    """The call so far, from PostgreSQL, so it still shows when MongoDB is down."""
    with store.connect() as conn:
        return conn.execute(
            """SELECT r.event_id, r.kind, r.value, r.outcome, o.document->'turn'->'extracted' AS extracted,
                      o.document->'turn'->>'agent' AS agent
               FROM call_responses r LEFT JOIN outbox o ON o.doc_id = 'calls:' || r.event_id
               WHERE starts_with(r.event_id, %s) AND r.processed_at IS NOT NULL AND r.kind <> 'finalize'
               ORDER BY r.received_at, r.event_id""", (thread_id + ":",)).fetchall()


def review_queue() -> list[dict]:
    """Open tickets, urgent first, each with what a person may do."""
    with store.connect() as conn:
        rows = store.BookingStore(conn).open_tickets()
    return [{**row, "actions": handoffs.allowed_actions(row)} for row in rows]


def results() -> dict:
    """The latest run in docs/results_raw.md, exactly as it was written."""
    from shramii.evaluate import read_runs

    runs = read_runs()
    return runs[-1] if runs else {"title": None, "rows": []}


def case_script(visit_id: str) -> dict | None:
    """The test case for this visit, so a reviewer can play it by hand. Promoted visits have none."""
    cases = json.loads((config.ROOT / "data" / "scenarios.json").read_text(encoding="utf-8"))["scenarios"]
    return next((case for case in cases if case["id"] == visit_id), None)


def evidence() -> dict:
    """The two queries a reviewer asks for, run now."""
    with store.connect() as conn:
        rows = schedule(conn)
    with mongo.connect() as client:
        db = mongo.database(client)
        return {"schedule": rows,
                "handoffs": list(db.decision_logs.find({"route": "human"}, {"visit_id": 1, "reason": 1, "priority": 1})),
                "call": next(iter(db.calls.aggregate(LONGEST_CALL)), None)}


def explain(error: Exception) -> str:
    """One plain sentence. Never a stack trace, a URL or a key."""
    if isinstance(error, config.MissingSetting):
        return f"{re.split(' ', str(error))[0]} is missing. Add it to the .env file and try again."
    if isinstance(error, psycopg.errors.UndefinedTable) or "No demo data" in str(error):
        return "There is no demo day yet. Press Reset demo day to load one."
    if isinstance(error, psycopg.OperationalError):
        return "PostgreSQL is not reachable. Start the databases, then reload this page."
    if isinstance(error, PyMongoError):
        return "MongoDB is not reachable. Bookings are safe; the logs will be sent later."
    return f"That did not work ({type(error).__name__}). Nothing was changed on screen; please try again."
