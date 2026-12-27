"""All PostgreSQL access. An API client would replace BookingStore in production."""

import psycopg
from psycopg.rows import dict_row
from psycopg.types.json import Jsonb

from shramii import config


def connect() -> psycopg.Connection:
    """Autocommit connection that only sees the demo schema."""
    conn = psycopg.connect(
        config.require("DATABASE_URL"), autocommit=True, prepare_threshold=0,
        row_factory=dict_row, connect_timeout=5,
    )
    conn.execute(f'SET search_path TO "{config.NAMESPACE}"')
    return conn


class BookingStore:
    def __init__(self, conn: psycopg.Connection):
        self.conn = conn

    def demo_run(self) -> dict:
        row = self.conn.execute("SELECT run_id, service_date FROM demo_run").fetchone()
        if row is None:
            raise RuntimeError("No demo data. Run: python -m shramii.cli seed")
        return row

    def visit(self, visit_id: str) -> dict | None:
        return self.conn.execute(
            """SELECT v.visit_id, v.status, v.service_date, v.reason, v.appliance, v.problem, v.landmark,
                      c.name AS customer, c.address, c.language, c.do_not_call
               FROM visits v JOIN customers c USING (customer_id) WHERE v.visit_id = %s""",
            (visit_id,),
        ).fetchone()

    def slots(self, service_date) -> list[dict]:
        return self.conn.execute(
            """SELECT s.technician_id, t.name AS technician, to_char(s.window_start, 'HH24:MI') AS window_start,
                      s.visit_id
               FROM schedule s JOIN technicians t USING (technician_id)
               WHERE s.service_date = %s ORDER BY t.name, s.window_start""",
            (service_date,),
        ).fetchall()

    def ticket_count(self, visit_id: str) -> int:
        row = self.conn.execute("SELECT count(*) AS n FROM handoffs WHERE visit_id = %s", (visit_id,)).fetchone()
        return row["n"]

    def save_event(self, event_id: str, visit_id: str, attempt: int, kind: str, value: str) -> dict:
        """Save an input before acknowledging it. A redelivery keeps the first row."""
        self.conn.execute(
            """INSERT INTO call_responses (event_id, visit_id, attempt, kind, value)
               VALUES (%s, %s, %s, %s, %s) ON CONFLICT (event_id) DO NOTHING""",
            (event_id, visit_id, attempt, kind, value),
        )
        return self.event(event_id)

    def event(self, event_id: str) -> dict:
        return self.conn.execute("SELECT * FROM call_responses WHERE event_id = %s", (event_id,)).fetchone()

    def commit_event(self, event_id: str, visit_id: str, decision: dict, details: dict,
                     documents: list[tuple[str, dict]]) -> dict:
        """Apply one event exactly once: booking, log records and outcome together."""
        with self.conn.transaction():
            event = self.conn.execute(
                "SELECT processed_at, outcome FROM call_responses WHERE event_id = %s FOR UPDATE", (event_id,)
            ).fetchone()
            if event["processed_at"] is not None:
                return event["outcome"]
            status = self.conn.execute(
                "SELECT status FROM visits WHERE visit_id = %s FOR UPDATE", (visit_id,)
            ).fetchone()["status"]

            outcome = dict(decision)
            if decision["action"] == "confirm" and status in ("booked", "confirmed"):
                self.conn.execute(
                    """UPDATE visits SET status = 'confirmed', reason = %s, appliance = %s, problem = %s,
                              landmark = %s, updated_at = now() WHERE visit_id = %s""",
                    (decision["reason"], details.get("appliance"), details.get("problem"),
                     details.get("landmark"), visit_id),
                )
            elif decision["action"] == "hold" and status != "cancelled":
                self.conn.execute(
                    "UPDATE visits SET status = 'held', reason = %s, updated_at = now() WHERE visit_id = %s",
                    (decision["reason"], visit_id),
                )
            elif decision["action"] in ("confirm", "hold"):
                outcome.update(action="ignored", reason=f"visit is {status}; nothing changed")

            for collection, document in documents:
                self.conn.execute(
                    """INSERT INTO outbox (doc_id, collection, document) VALUES (%s, %s, %s)
                       ON CONFLICT (doc_id) DO NOTHING""",
                    (f"{collection}:{event_id}", collection, Jsonb(document)),
                )
            self.conn.execute(
                "UPDATE call_responses SET outcome = %s, processed_at = now() WHERE event_id = %s",
                (Jsonb(outcome), event_id),
            )
        return outcome
