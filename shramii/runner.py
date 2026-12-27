"""Runs calls and human resolutions. The CLI, the tests and later the dashboard use these."""

import json
import uuid
from contextlib import contextmanager

import langsmith as ls
from langgraph.checkpoint.postgres import PostgresSaver
from langgraph.types import Command

from shramii import handoffs, llm, mongo, rag, store
from shramii.extraction import ExtractionFailed
from shramii.graph import build_graph

SCRIPTS = {
    "V01": [("key", "1"), ("text", "Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11.")],
    "V02": [("key", "7"), ("key", "7")],
    "V04": [("key", "1"), ("text", "Actually, I will not be home"), ("text", "Cancel it")],
    "V07": [("key", "3"),
            ("text", "Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho?"),
            ("text", "Haan, woh theek hai")],
    "V08": [("key", "1"),
            ("text", "AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe"),
            ("text", "2 baje theek hai")],
}


class _LazyModel:
    """Build the Sarvam client only if a turn needs it, so a replay needs no model."""

    model = None

    def invoke(self, messages):
        if self.model is None:
            self.model = llm.chat_model()
        return self.model.invoke(messages)


@contextmanager
def _session(model=None, faq=None):
    """Fresh connections and a fresh graph: all call state comes from PostgreSQL."""
    with store.connect() as conn, store.connect() as checkpoint_conn, mongo.connect() as client:
        saver = PostgresSaver(checkpoint_conn)
        saver.setup()
        bookings = store.BookingStore(conn)
        database = mongo.database(client)
        yield bookings, database, build_graph(bookings, model or _LazyModel(), database, saver,
                                               faq or rag.shared())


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
        "do_not_call": visit["do_not_call"],
        "waitlist": bookings.waitlist(),
    }


def run_call(visit_id: str = "V01", script: list | None = None, model=None, attempt: int = 1,
             faq=None) -> dict:
    """Deliver scripted events to one call attempt. Event IDs are stable, so a rerun is a replay.

    status is "suppressed" (nothing saved), "failed" (model could not read a reply) or "ok".
    """
    script = SCRIPTS[visit_id] if script is None else script
    turns: list[dict] = []
    with _session(model, faq) as (bookings, database, graph):
        thread_id = f"{bookings.demo_run()['run_id']}:{visit_id}:{attempt}"
        config = {"configurable": {"thread_id": thread_id}}
        result = {"thread_id": thread_id, "trace_id": None, "turns": turns, "status": "ok"}
        opted_out = bookings.visit(visit_id)["do_not_call"]
        if opted_out and bookings.event(f"{thread_id}:1") is None:
            return {**result, "status": "suppressed"}  # refused before dialling

        event_id = None

        def record(event_id, kind, value, replayed):
            state = graph.get_state(config).values
            outcome = bookings.event(event_id)["outcome"]
            turns.append({
                "event_id": event_id, "kind": kind, "value": value, "replayed": replayed, "outcome": outcome,
                "extracted": state.get("reply") if kind == "text" and not replayed else None,
                "agent_reply": outcome["reply"], "after": snapshot_visit(bookings, visit_id),
            })

        try:
            # One trace for the whole call. Only mock identifiers go in.
            with ls.trace(name=f"shramii_call_{visit_id}", run_type="chain",
                          inputs={"visit_id": visit_id, "attempt": attempt, "case": visit_id}) as trace:
                result["trace_id"] = str(trace.trace_id) if ls.utils.tracing_is_enabled() else None
                if not graph.get_state(config).values:
                    graph.invoke({"visit_id": visit_id, "attempt": attempt, "thread_id": thread_id,
                                  "trace_id": result["trace_id"]}, config)

                for number, (kind, value) in enumerate(script, 1):
                    event_id = f"{thread_id}:{number}"
                    saved = bookings.event(event_id)
                    if saved and saved["processed_at"]:
                        record(event_id, kind, value, replayed=True)
                        continue
                    if saved is None:
                        if bookings.visit(visit_id)["do_not_call"]:
                            result["status"] = "suppressed"
                            break
                        if bookings.thread_failed(thread_id) or graph.get_state(config).next in ((), ("await_human",)):
                            break  # the call is over
                        saved = bookings.save_event(event_id, visit_id, attempt, kind, value)

                    pending = graph.get_state(config).next
                    if pending and pending != ("wait_for_reply",):
                        graph.invoke(None, config)  # finish a turn that stopped part way
                    if bookings.event(event_id)["processed_at"] is None:
                        if graph.get_state(config).next != ("wait_for_reply",):
                            raise RuntimeError(f"The call {thread_id} is not waiting for a reply")
                        graph.invoke(Command(resume={"event_id": event_id, "kind": kind, "value": value}), config)
                    record(event_id, kind, value, replayed=False)
                mongo.send_outbox(bookings.conn, database)
                trace.end(outputs={"status": bookings.visit(visit_id)["status"]})
        except ExtractionFailed:
            # The error left the trace, so LangSmith shows it. Now hold the visit (SPEC section 11).
            number = int(event_id.rsplit(":", 1)[1])
            kind, value = script[number - 1]
            _fail_event(bookings, database, graph.get_state(config).values, event_id, visit_id,
                        result["trace_id"])
            record(event_id, kind, value, replayed=False)
            result["status"] = "failed"
    return result


def _fail_event(bookings, database, state: dict, event_id: str, visit_id: str, trace_id) -> None:
    reason = f"{visit_id} reply could not be read after two attempts."
    proposal = {
        "action": "failed", "reason_code": "unreadable_reply", "reason": reason, "change": "hold",
        "say": ["unreadable"], "blocks_visit": True, "priority": "normal",
        "tickets": [{"reason_code": "unreadable_reply", "reason": reason, "priority": "normal",
                     "blocks_visit": True}],
    }
    event = bookings.event(event_id)
    bookings.commit_event(event_id, visit_id, proposal, {
        "thread_id": state["thread_id"], "attempt": state["attempt"], "turn": state["turn"],
        "kind": event["kind"], "value": event["value"], "heard": state["heard"],
        "language": state["language"], "node": "detail_agent", "trace_id": trace_id,
    })
    mongo.send_outbox(bookings.conn, database)


def resolve(handoff_id: int, action: str, event_id: str | None = None) -> dict:
    """A person's action on a ticket. Each new action gets a new event ID; a redelivery reuses it."""
    with _session() as (bookings, database, graph):
        ticket = bookings.ticket(handoff_id)
        if ticket is None:
            raise ValueError(f"No ticket {handoff_id}")
        if action not in handoffs.allowed_actions(ticket):
            raise ValueError(f"Ticket {handoff_id} allows: {', '.join(handoffs.allowed_actions(ticket))}")
        run_id = bookings.demo_run()["run_id"]
        event_id = event_id or f"{run_id}:{ticket['visit_id']}:human:{uuid.uuid4().hex[:12]}"
        event = bookings.save_event(event_id, ticket["visit_id"], 0, "human_resolution",
                                    json.dumps({"handoff_id": handoff_id, "action": action}))
        resumed = False
        if event["processed_at"] is None:
            config = {"configurable": {"thread_id": ticket["thread_id"]}}
            with ls.trace(name="shramii_resolve", run_type="chain",
                          inputs={"handoff_id": handoff_id, "action": action}):
                # Only a paused call is resumed. Model failures and never-called visits have none.
                if (ticket["thread_id"] and ticket["blocks_visit"]
                        and graph.get_state(config).next == ("await_human",)):
                    graph.invoke(Command(resume={"event_id": event_id}), config)
                    resumed = True
                if bookings.event(event_id)["processed_at"] is None:
                    handoffs.apply(bookings, database, event_id)
        return {"event_id": event_id, "resumed_graph": resumed, "outcome": bookings.event(event_id)["outcome"],
                "after": snapshot_visit(bookings, ticket["visit_id"])}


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
