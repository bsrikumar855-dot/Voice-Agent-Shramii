"""One mock day: 10 visits, 12 slots, 3 technicians, 4 waiting customers. All data is fake."""

import secrets
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

from pymongo.errors import PyMongoError

from shramii import config, mongo, store

TECHNICIANS = [("T1", "Asha"), ("T2", "Bala"), ("T3", "Dev")]
WINDOWS = ["09:00", "11:00", "14:00", "16:00"]
# SPEC.md section 9: rows are technicians, columns are windows. None is an open slot.
GRID = {
    "T1": ["V01", "V04", "V07", "V10"],
    "T2": ["V02", "V05", "V08", None],
    "T3": ["V03", "V06", "V09", None],
}
HINDI_SPEAKERS = {"V01", "V06", "V08"}
WAITLIST = [  # id, accepted window, appliance, problem, landmark
    ("W01", "11:00", "washing machine", "not spinning", "near the demo water tank"),
    ("W02", "09:00", "AC", "not cooling", "behind the sample library"),
    ("W03", "14:00", "geyser", "not heating", "opposite the test school"),
    ("W04", "09:00", "microwave", "not starting", "beside the mock post office"),
]
TABLES = ["customers", "technicians", "visits", "schedule", "waitlist",
          "call_responses", "handoffs", "outbox", "demo_run"]


def tomorrow() -> date:
    return datetime.now(ZoneInfo("Asia/Kolkata")).date() + timedelta(days=1)


def apply_schema(conn) -> None:
    conn.execute(f'CREATE SCHEMA IF NOT EXISTS "{config.NAMESPACE}"')
    conn.execute(f'SET search_path TO "{config.NAMESPACE}"')
    # prepare=False: a prepared statement cannot hold several commands.
    conn.execute((config.ROOT / "sql" / "schema.sql").read_text(encoding="utf-8"), prepare=False)


def _add_customer(conn, customer_id: str, label: str, number: int, language: str) -> None:
    # A phone number starting with zeros cannot belong to a real Indian mobile.
    conn.execute(
        "INSERT INTO customers (customer_id, name, phone, address, language) VALUES (%s, %s, %s, %s, %s)",
        (customer_id, f"Demo Customer {label}", f"+91-00000-{number:05d}",
         f"{number} Fake Street, Testnagar", language),
    )


def seed(service_date: date | None = None) -> dict:
    """Reset only this demo's tables and collections, then load the mock day."""
    service_date = service_date or tomorrow()
    run_id = f"demo{secrets.token_hex(4)}"
    with store.connect() as conn:
        apply_schema(conn)
        with conn.transaction():
            tables = ", ".join(f'"{config.NAMESPACE}".{name}' for name in TABLES)
            conn.execute(f"TRUNCATE {tables} RESTART IDENTITY CASCADE")
            for technician_id, name in TECHNICIANS:
                conn.execute("INSERT INTO technicians VALUES (%s, %s)", (technician_id, name))
            for number in range(1, 11):
                visit_id = f"V{number:02d}"
                _add_customer(conn, f"C{number:02d}", visit_id, number,
                              "hi" if visit_id in HINDI_SPEAKERS else "en")
                conn.execute(
                    "INSERT INTO visits (visit_id, customer_id, service_date) VALUES (%s, %s, %s)",
                    (visit_id, f"C{number:02d}", service_date),
                )
            for technician_id, visits in GRID.items():
                for window, visit_id in zip(WINDOWS, visits):
                    conn.execute(
                        "INSERT INTO schedule VALUES (%s, %s, %s, %s, %s)",
                        (technician_id, service_date, window, visit_id, None if visit_id else "open at seeding"),
                    )
            for position, (waitlist_id, window, appliance, problem, landmark) in enumerate(WAITLIST, 1):
                _add_customer(conn, f"C{10 + position:02d}", waitlist_id, 10 + position, "en")
                conn.execute(
                    """INSERT INTO waitlist (waitlist_id, customer_id, position, accepted_window,
                                             appliance, problem, landmark)
                       VALUES (%s, %s, %s, %s, %s, %s, %s)""",
                    (waitlist_id, f"C{10 + position:02d}", position, window, appliance, problem, landmark),
                )
            conn.execute("INSERT INTO demo_run VALUES (%s, %s)", (run_id, service_date))

    mongo_reset = True
    try:
        with mongo.connect() as client:
            db = mongo.database(client)
            db.calls.delete_many({})
            db.decision_logs.delete_many({})
    except PyMongoError:
        mongo_reset = False
    return {"run_id": run_id, "service_date": service_date, "mongo_reset": mongo_reset}
