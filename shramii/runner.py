"""Runs a scripted call. The CLI and tests use these same functions."""

import langsmith as ls
from langgraph.checkpoint.postgres import PostgresSaver
from langgraph.types import Command

from shramii import llm, mongo, store
from shramii.graph import build_graph

V01_SCRIPT = [
    ("key", "1"),
    ("text", "Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11."),
]
SCRIPTS = {"V01": V01_SCRIPT}


class _LazyModel:
    """Build the Sarvam client only if a turn needs it, so a replay needs no model."""

    model = None

    def invoke(self, messages):
        if self.model is None:
            self.model = llm.chat_model()
        return self.model.invoke(messages)


def snapshot_visit(bookings: store.BookingStore, visit_id: str) -> dict:
    visit = bookings.visit(visit_id)
    slot = next((s for s in bookings.slots(visit["service_date"]) if s["visit_id"] == visit_id), None)
    return {
        "status": visit["status"],
        "technician": slot and slot["technician"],
        "window": slot and slot["window_start"],
        "tickets": bookings.ticket_count(visit_id),
        "appliance": visit["appliance"],
        "problem": visit["problem"],
        "landmark": visit["landmark"],
        "reason": visit["reason"],
    }


def run_call(visit_id: str = "V01", script: list | None = None, model=None, attempt: int = 1) -> dict:
    """Deliver the scripted events. Event IDs are stable, so running twice is a replay."""
    script = SCRIPTS[visit_id] if script is None else script
    model = model or _LazyModel()
    turns = []
    with store.connect() as conn, store.connect() as checkpoint_conn, mongo.connect() as client:
        bookings = store.BookingStore(conn)
        run_id = bookings.demo_run()["run_id"]
        thread_id = f"{run_id}:{visit_id}:{attempt}"
        saver = PostgresSaver(checkpoint_conn)
        saver.setup()
        graph = build_graph(bookings, model, mongo.database(client), saver)
        config = {"configurable": {"thread_id": thread_id}}

        # One trace for the whole call. Only mock identifiers go in.
        with ls.trace(name=f"shramii_call_{visit_id}", run_type="chain",
                      inputs={"visit_id": visit_id, "attempt": attempt, "case": visit_id}) as trace:
            trace_id = str(trace.trace_id) if ls.utils.tracing_is_enabled() else None
            if not graph.get_state(config).values:
                graph.invoke({"visit_id": visit_id, "attempt": attempt, "thread_id": thread_id,
                              "trace_id": trace_id}, config)

            for number, (kind, value) in enumerate(script, 1):
                event_id = f"{thread_id}:{number}"
                event = bookings.save_event(event_id, visit_id, attempt, kind, value)
                replayed = event["processed_at"] is not None
                if not replayed:
                    pending = graph.get_state(config).next
                    if pending and pending != ("wait_for_reply",):
                        graph.invoke(None, config)  # finish a turn that stopped part way
                    if bookings.event(event_id)["processed_at"] is None:
                        if graph.get_state(config).next != ("wait_for_reply",):
                            raise RuntimeError(f"The call {thread_id} is not waiting for a reply")
                        graph.invoke(Command(resume={"event_id": event_id, "kind": kind, "value": value}), config)
                state = graph.get_state(config).values
                turns.append({
                    "event_id": event_id, "kind": kind, "value": value, "replayed": replayed,
                    "outcome": bookings.event(event_id)["outcome"],
                    "extracted": state.get("reply") if kind == "text" else None,
                    "agent_reply": state.get("say"),
                    "after": snapshot_visit(bookings, visit_id),
                })
            mongo.send_outbox(conn, mongo.database(client))
            trace.end(outputs={"status": bookings.visit(visit_id)["status"]})
    return {"thread_id": thread_id, "trace_id": trace_id, "turns": turns}


def fingerprint() -> dict:
    """Everything a replay could change, in comparable form."""
    with store.connect() as conn, mongo.connect() as client:
        db = mongo.database(client)
        result = {}
        for table, order in [("visits", "visit_id"), ("schedule", "technician_id, window_start"),
                             ("waitlist", "position"), ("call_responses", "event_id"),
                             ("handoffs", "handoff_id"), ("outbox", "doc_id"),
                             ("checkpoints", "thread_id, checkpoint_id")]:
            result[f"postgres.{table}"] = conn.execute(f"SELECT * FROM {table} ORDER BY {order}").fetchall()
        for name in ("calls", "decision_logs"):
            result[f"mongo.{name}"] = list(db[name].find().sort("_id"))
    return result
