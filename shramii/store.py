"""All PostgreSQL access. An API client would replace BookingStore in production.

commit_event is the only way a booking changes. Locks are always taken in this order:
event, visit, ticket, the day's schedule rows (technician, time), waiting-list row.
"""

from contextlib import contextmanager

import psycopg
from psycopg.rows import dict_row
from psycopg.types.json import Jsonb

from shramii import config, replies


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

    # Reads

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
                      s.visit_id, s.open_reason
               FROM schedule s JOIN technicians t USING (technician_id)
               WHERE s.service_date = %s ORDER BY s.technician_id, s.window_start""",
            (service_date,),
        ).fetchall()

    def waitlist(self) -> dict:
        rows = self.conn.execute("SELECT waitlist_id, status FROM waitlist ORDER BY position").fetchall()
        return {row["waitlist_id"]: row["status"] for row in rows}

    def set_language(self, visit_id: str, language: str) -> None:
        self.conn.execute("UPDATE customers SET language = %s WHERE customer_id = "
                          "(SELECT customer_id FROM visits WHERE visit_id = %s)", (language, visit_id))

    def ticket_count(self, visit_id: str) -> int:
        row = self.conn.execute("SELECT count(*) AS n FROM handoffs WHERE visit_id = %s", (visit_id,)).fetchone()
        return row["n"]

    def ticket(self, handoff_id: int) -> dict | None:
        return self.conn.execute("SELECT * FROM handoffs WHERE handoff_id = %s", (handoff_id,)).fetchone()

    def open_tickets(self) -> list[dict]:
        return self.conn.execute(
            """SELECT * FROM handoffs WHERE status = 'open'
               ORDER BY priority = 'urgent' DESC, created_at, handoff_id"""
        ).fetchall()

    def pending_retries(self) -> list[str]:
        """Visits owed one more call: not answered, or "call me later". Worked out from call_responses."""
        rows = self.conn.execute(
            """SELECT r.visit_id FROM call_responses r
               JOIN visits v USING (visit_id) JOIN customers c USING (customer_id)
               WHERE r.outcome->>'action' = 'retry'
                 AND v.status = 'booked' AND NOT c.do_not_call
                 AND NOT EXISTS (SELECT 1 FROM call_responses later
                                 WHERE later.visit_id = r.visit_id AND later.attempt > r.attempt)
               ORDER BY r.visit_id"""
        ).fetchall()
        return [row["visit_id"] for row in rows]

    # Events

    def save_event(self, event_id: str, visit_id: str, attempt: int, kind: str, value: str) -> dict:
        """Save an input before acknowledging it. A redelivery keeps the first row."""
        self.conn.execute(
            """INSERT INTO call_responses (event_id, visit_id, attempt, kind, value)
               VALUES (%s, %s, %s, %s, %s) ON CONFLICT (event_id) DO NOTHING""",
            (event_id, visit_id, attempt, kind, value),
        )
        return self.event(event_id)

    def event(self, event_id: str) -> dict | None:
        return self.conn.execute("SELECT * FROM call_responses WHERE event_id = %s", (event_id,)).fetchone()

    def thread_failed(self, thread_id: str) -> bool:
        return self.conn.execute(
            "SELECT 1 FROM call_responses WHERE starts_with(event_id, %s) AND outcome->>'action' = 'failed'",
            (thread_id + ":",),
        ).fetchone() is not None

    def last_attempt(self, visit_id: str) -> int:
        """0 if this visit was never called."""
        return self.conn.execute("SELECT COALESCE(max(attempt), 0) AS n FROM call_responses WHERE visit_id = %s",
                                 (visit_id,)).fetchone()["n"]

    def next_event_id(self, thread_id: str) -> str:
        row = self.conn.execute("SELECT count(*) AS n FROM call_responses WHERE starts_with(event_id, %s)",
                                (thread_id + ":",)).fetchone()
        return f"{thread_id}:{row['n'] + 1}"

    def finalize_count(self, visit_id: str) -> int:
        return self.conn.execute("SELECT count(*) AS n FROM call_responses WHERE visit_id = %s AND kind = 'finalize'",
                                 (visit_id,)).fetchone()["n"]

    @contextmanager
    def call_lock(self, thread_id: str):
        """One event at a time per call. The database releases it if this process dies."""
        self.conn.execute("SELECT pg_advisory_lock(hashtextextended(%s, 0))", (thread_id,))
        try:
            yield
        finally:
            self.conn.execute("SELECT pg_advisory_unlock(hashtextextended(%s, 0))", (thread_id,))

    def write_day_reasons(self, day) -> None:
        """One reason for every open slot and everyone still waiting. Running it again changes nothing."""
        with self.conn.transaction():
            self._lock_schedule(day)
            waiting = self.conn.execute(
                """SELECT waitlist_id, position, status, to_char(accepted_window, 'HH24:MI') AS w
                   FROM waitlist ORDER BY position FOR UPDATE""").fetchall()
            for slot in self.conn.execute(
                "SELECT technician_id, window_start, to_char(window_start, 'HH24:MI') AS w FROM schedule"
                " WHERE service_date = %s AND visit_id IS NULL AND open_reason = 'open at seeding'", (day,)
            ).fetchall():
                takers = [r["waitlist_id"] for r in waiting if r["status"] == "waiting" and r["w"] == slot["w"]]
                why = f"{', '.join(takers)} could take it" if takers else f"nobody waiting accepts {slot['w']}"
                self.conn.execute(
                    """UPDATE schedule SET open_reason = %s
                       WHERE technician_id = %s AND service_date = %s AND window_start = %s""",
                    (f"never booked; {why}", slot["technician_id"], day, slot["window_start"]))
            for row in waiting:
                if row["status"] != "waiting":
                    continue
                ahead = next((r["waitlist_id"] for r in waiting if r["status"] == "promoted" and r["w"] == row["w"]), None)
                why = (f"the freed {row['w']} slot went to {ahead}, who was ahead" if ahead
                       else f"accepts only {row['w']}, and no {row['w']} slot was released")
                self.conn.execute("UPDATE waitlist SET reason = %s WHERE waitlist_id = %s AND reason IS DISTINCT FROM %s",
                                  (f"{row['waitlist_id']} still waits: {why}.", row["waitlist_id"],
                                   f"{row['waitlist_id']} still waits: {why}."))

    # The one write path for bookings

    def commit_event(self, event_id: str, visit_id: str, proposal: dict, context: dict) -> dict:
        """Apply one event exactly once: booking, tickets, log records and outcome together."""
        with self.conn.transaction():
            event = self.conn.execute(
                "SELECT processed_at, outcome FROM call_responses WHERE event_id = %s FOR UPDATE", (event_id,)
            ).fetchone()
            if event["processed_at"] is not None:
                return event["outcome"]
            visit = self.conn.execute(
                "SELECT * FROM visits WHERE visit_id = %s FOR UPDATE", (visit_id,)
            ).fetchone()

            if proposal.get("do_not_call"):
                self.conn.execute(
                    """UPDATE customers SET do_not_call = true, do_not_call_at = now()
                       WHERE customer_id = %s AND NOT do_not_call""",
                    (visit["customer_id"],),
                )

            outcome = {k: proposal.get(k) for k in
                       ("action", "reason_code", "reason", "priority", "blocks_visit", "pending", "key", "counts", "check")}
            outcome.update(say=list(proposal.get("say") or []), offered=list(proposal.get("offered") or []),
                           window_asked=proposal.get("window"), tickets=[], promoted=None,
                           faq_answer=context.get("faq_answer"), faq=context.get("faq"))

            resolve = proposal.get("resolve")
            ticket_row = None
            if resolve:
                ticket_row, refusal = self._lock_ticket(resolve, visit)
                if refusal:
                    outcome.update(action="ignored", reason=refusal)
                    proposal = {**proposal, "change": "none"}
                    ticket_row = None

            self._apply(visit, proposal, outcome, from_person=bool(resolve))

            if ticket_row:
                self.conn.execute(
                    """UPDATE handoffs SET status = 'resolved', resolution = %s, resolution_event_id = %s,
                              resolved_at = now() WHERE handoff_id = %s""",
                    (resolve["action"], event_id, ticket_row["handoff_id"]),
                )
            for item in proposal.get("tickets") or []:
                row = self.conn.execute(
                    """INSERT INTO handoffs (visit_id, event_id, reason_code, reason, priority, blocks_visit, thread_id)
                       VALUES (%s, %s, %s, %s, %s, %s, %s)
                       ON CONFLICT (event_id, reason_code) DO NOTHING RETURNING handoff_id""",
                    (visit_id, event_id, item["reason_code"], item["reason"], item["priority"],
                     item["blocks_visit"], context.get("thread_id")),
                ).fetchone()
                if row:
                    outcome["tickets"].append({"handoff_id": row["handoff_id"], **item})

            self._describe(visit, outcome)
            outcome["reply"] = replies.say(outcome, context.get("language") or "en")
            for collection, document in replies.records(outcome, {**context, "event_id": event_id,
                                                                  "visit_id": visit_id}):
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

    def _lock_ticket(self, resolve: dict, visit: dict) -> tuple[dict | None, str | None]:
        """Lock an open ticket, or say why the person's action cannot be taken."""
        row = self.conn.execute(
            "SELECT * FROM handoffs WHERE handoff_id = %s AND visit_id = %s FOR UPDATE",
            (resolve["handoff_id"], visit["visit_id"]),
        ).fetchone()
        if row is None:
            return None, "no such ticket for this visit"
        if row["status"] != "open":
            return None, "ticket is already resolved; nothing changed"
        if resolve["action"].startswith("confirm"):
            opted_out = self.conn.execute(
                "SELECT do_not_call FROM customers WHERE customer_id = %s", (visit["customer_id"],)
            ).fetchone()["do_not_call"]
            if opted_out:
                return None, "refused: the customer opted out"
            # confirm_safe clears the hazard on this ticket; a plain confirm clears nothing.
            exempt = row["handoff_id"] if resolve["action"] == "confirm_safe" else 0
            if self.conn.execute(
                "SELECT 1 FROM handoffs WHERE visit_id = %s AND status = 'open' AND priority = 'urgent'"
                " AND handoff_id <> %s", (visit["visit_id"], exempt)
            ).fetchone():
                return None, "refused: a safety concern is still open"
        return row, None

    def _apply(self, visit: dict, proposal: dict, outcome: dict, from_person: bool) -> None:
        """Apply the booking change if the current state allows it, and record what happened."""
        visit_id, day, status = visit["visit_id"], visit["service_date"], visit["status"]
        change = proposal.get("change") or "none"
        outcome["window_before"] = self._window(visit_id)
        # Only a person may change a held visit. A cancelled visit stays cancelled.
        changeable = status in ("booked", "confirmed") or (from_person and status == "held")

        def refuse():
            outcome.update(action="ignored", reason=f"{visit_id} is {status}; nothing changed",
                           say=["not_changed"], pending=None)

        def set_status(new: str) -> None:
            self.conn.execute(
                """UPDATE visits SET status = %s, reason = %s, updated_at = now(),
                          appliance = COALESCE(%s, appliance), problem = COALESCE(%s, problem),
                          landmark = COALESCE(%s, landmark) WHERE visit_id = %s""",
                (new, outcome["reason"], *[(proposal.get("details") or {}).get(k)
                                           for k in ("appliance", "problem", "landmark")], visit_id),
            )

        if change == "hold":
            if status != "cancelled":
                set_status("held")
        elif change == "withdraw":
            if status == "confirmed":
                set_status("booked")
        elif change in ("confirm", "cancel", "move") and not changeable:
            refuse()
        elif change == "confirm":
            set_status("confirmed")
        elif change == "cancel":
            slots = self._lock_schedule(day)
            old = next((s for s in slots if s["visit_id"] == visit_id), None)
            set_status("cancelled")
            if old:
                outcome["promoted"] = self._release(day, old, visit_id)
        elif change == "move":
            slots = self._lock_schedule(day)
            old = next((s for s in slots if s["visit_id"] == visit_id), None)
            target = proposal["window"]
            if old and old["window_start"] == target:
                set_status("confirmed")  # already there: keep the booking
                return
            free = next((s for s in slots if s["window_start"] == target and s["visit_id"] is None), None)
            if free is None:
                offered = sorted({s["window_start"] for s in slots if s["visit_id"] is None})
                outcome.update(action="conflict", reason_code="slot_taken",
                               reason=f"{visit_id} could not move to {target}: it was just taken.",
                               offered=offered or [old["window_start"]], say=["slot_taken"], pending="time_choice")
                return
            outcome["reason"] = (f"{visit_id} moved {old['window_start']} to {target}: "
                                 "the customer chose an open slot.")
            self.conn.execute(
                """UPDATE schedule SET visit_id = NULL WHERE technician_id = %s AND service_date = %s
                   AND window_start = %s""", (old["technician_id"], day, old["window_start"]))
            self.conn.execute(
                """UPDATE schedule SET visit_id = %s, open_reason = NULL WHERE technician_id = %s
                   AND service_date = %s AND window_start = %s""",
                (visit_id, free["technician_id"], day, target))
            set_status("confirmed")
            outcome["promoted"] = self._fill(day, old, visit_id)

    def _lock_schedule(self, day) -> list[dict]:
        return self.conn.execute(
            """SELECT technician_id, to_char(window_start, 'HH24:MI') AS window_start, visit_id FROM schedule
               WHERE service_date = %s ORDER BY technician_id, schedule.window_start FOR UPDATE""",
            (day,),
        ).fetchall()

    def _release(self, day, slot: dict, leaving: str) -> str | None:
        self.conn.execute(
            """UPDATE schedule SET visit_id = NULL WHERE technician_id = %s AND service_date = %s
               AND window_start = %s""", (slot["technician_id"], day, slot["window_start"]))
        return self._fill(day, slot, leaving)

    def _fill(self, day, slot: dict, leaving: str) -> str | None:
        """Give a freed slot to the earliest eligible waiting customer, as a booked visit."""
        where = (slot["technician_id"], day, slot["window_start"])
        waiting = self.conn.execute(
            """SELECT w.* FROM waitlist w JOIN customers c USING (customer_id)
               WHERE w.status = 'waiting' AND w.accepted_window = %s AND NOT c.do_not_call
               ORDER BY w.position LIMIT 1 FOR UPDATE OF w""",
            (slot["window_start"],),
        ).fetchone()
        if waiting is None:
            self.conn.execute(
                """UPDATE schedule SET open_reason = %s WHERE technician_id = %s AND service_date = %s
                   AND window_start = %s""",
                (f"freed by {leaving}; nobody waiting accepts {slot['window_start']}", *where))
            return None
        new_visit = waiting["waitlist_id"]
        reason = f"{new_visit} promoted into {slot['window_start']}, freed by {leaving}"
        self.conn.execute(
            """INSERT INTO visits (visit_id, customer_id, service_date, reason, appliance, problem, landmark)
               VALUES (%s, %s, %s, %s, %s, %s, %s)""",
            (new_visit, waiting["customer_id"], day, reason + "; not confirmed yet.", waiting["appliance"], waiting["problem"],
             waiting["landmark"]))
        self.conn.execute(
            """UPDATE schedule SET visit_id = %s, open_reason = NULL WHERE technician_id = %s
               AND service_date = %s AND window_start = %s""", (new_visit, *where))
        self.conn.execute(
            "UPDATE waitlist SET status = 'promoted', visit_id = %s, reason = %s WHERE waitlist_id = %s",
            (new_visit, reason + ".", new_visit))
        return new_visit

    def _window(self, visit_id: str) -> str | None:
        row = self.conn.execute(
            "SELECT to_char(window_start, 'HH24:MI') AS w FROM schedule WHERE visit_id = %s", (visit_id,)
        ).fetchone()
        return row and row["w"]

    def _describe(self, visit: dict, outcome: dict) -> None:
        """Facts after the change, for the reply and the log."""
        row = self.conn.execute(
            """SELECT v.status, c.do_not_call, t.name AS technician, to_char(s.window_start, 'HH24:MI') AS w
               FROM visits v JOIN customers c USING (customer_id)
               LEFT JOIN schedule s ON s.visit_id = v.visit_id
               LEFT JOIN technicians t ON t.technician_id = s.technician_id
               WHERE v.visit_id = %s""",
            (visit["visit_id"],),
        ).fetchone()
        outcome.update(status=row["status"], opted_out=row["do_not_call"], technician=row["technician"],
                       window_now=row["w"])
