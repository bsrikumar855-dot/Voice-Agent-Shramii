"""Runs calls and human resolutions. The CLI, the dashboard and the tests all use these."""

import json
import re
import unicodedata
import uuid
from contextlib import contextmanager
from typing import NamedTuple

import langsmith as ls
from langgraph.checkpoint.postgres import PostgresSaver
from langgraph.types import Command

from shramii import config as settings
from shramii import guardrails, handoffs, llm, mongo, rag, seed, store
from shramii.decision import asks_time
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


def default_model():
    return _LazyModel()


class Session(NamedTuple):
    bookings: store.BookingStore
    database: object
    graph: object
    model: object


@contextmanager
def _session(model=None, faq=None):
    """Fresh connections and a fresh graph: all call state comes from PostgreSQL."""
    model = model or default_model()
    with store.connect() as conn, store.connect() as checkpoint_conn, mongo.connect() as client:
        saver = PostgresSaver(checkpoint_conn)
        saver.setup()
        bookings, database = store.BookingStore(conn), mongo.database(client)
        graph = build_graph(bookings, model, database, saver, faq or rag.shared())
        yield Session(bookings, database, graph, model)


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


def _config(thread_id: str) -> dict:
    return {"configurable": {"thread_id": thread_id}}


def _trace_id() -> str | None:
    run = ls.get_current_run_tree()
    return str(run.trace_id) if run and ls.utils.tracing_is_enabled() else None


def _waiting(s: Session, thread_id: str) -> bool:
    return s.graph.get_state(_config(thread_id)).next == ("wait_for_reply",)


def start_call(visit_id: str, attempt: int | None = None, session: Session | None = None,
               language: str | None = None) -> dict:
    """Start a call, or pick up the one still open. The dashboard and the scripted runner share this.

    status: "waiting", "ended", "suppressed" (opted out), "out_of_date" (the demo day is not tomorrow),
    or "held" / "cancelled" when a call cannot help.
    """
    if session is None:
        with _session() as opened, _trace(f"shramii_call_{visit_id}", visit_id):
            return start_call(visit_id, attempt, opened, language)
    bookings, graph = session.bookings, session.graph
    visit, run = bookings.visit(visit_id), bookings.demo_run()
    run_id = run["run_id"]
    new_call = False
    if attempt is None:
        last = bookings.last_attempt(visit_id)
        attempt = max(last, 1)
        if last and not _waiting(session, f"{run_id}:{visit_id}:{last}"):
            attempt, new_call = last + 1, True
    thread_id = f"{run_id}:{visit_id}:{attempt}"
    call = {"thread_id": thread_id, "visit_id": visit_id, "attempt": attempt, "status": "waiting",
            "agent_says": "", "next_event_id": bookings.next_event_id(thread_id)}
    if run["service_date"] != seed.tomorrow():
        return {**call, "status": "out_of_date"}  # every sentence says "tomorrow"
    if visit["do_not_call"] and bookings.event(f"{thread_id}:1") is None:
        return {**call, "status": "suppressed"}  # refused before dialling
    if new_call and visit["status"] in ("held", "cancelled"):
        return {**call, "status": visit["status"]}
    if not graph.get_state(_config(thread_id)).values:
        if language:  # chosen on the dashboard before the call
            bookings.set_language(visit_id, language)
        # Hindi or Tamil chosen before the call stays. English is where every call starts, so it follows the customer.
        graph.invoke({"visit_id": visit_id, "attempt": attempt, "thread_id": thread_id,
                      "trace_id": _trace_id(), "asked_language": language in ("hi", "ta")}, _config(thread_id))
    if not _waiting(session, thread_id):
        call["status"] = "ended"
    return {**call, "agent_says": graph.get_state(_config(thread_id)).values.get("say", "")}


def clean_input(kind: str, value: str, asked_time: bool) -> tuple[str, str]:
    """Drop control characters, and read text that is only one phone key as that key.

    A digit typed right after we asked about a time is a time: "14:00 or 16:00?" "2".
    """
    value = "".join(c for c in value if c in "\n\t" or unicodedata.category(c) != "Cc")
    if kind == "text" and re.fullmatch(r"[*#]" if asked_time else r"[0-9*#]", value.strip()):
        return "key", value.strip()
    return kind, value


def _turn(s: Session, thread_id: str, event_id: str, replayed: bool) -> dict:
    visit_id, event = thread_id.split(":")[1], s.bookings.event(event_id)
    reply = s.graph.get_state(_config(thread_id)).values.get("reply")
    return {
        "status": "ok", "event_id": event_id, "kind": event["kind"], "value": event["value"], "replayed": replayed,
        "outcome": event["outcome"], "extracted": reply if event["kind"] == "text" and not replayed else None,
        "agent_reply": event["outcome"]["reply"], "after": snapshot_visit(s.bookings, visit_id),
        "call_open": _waiting(s, thread_id), "next_event_id": s.bookings.next_event_id(thread_id),
    }


def send_turn(thread_id: str, event_id: str, kind: str, value: str, session: Session | None = None) -> dict:
    """Deliver one customer event. The caller makes the event ID once, so sending it again is a replay.

    Without a session, a reply the model cannot read holds the visit. With one, the error is raised
    so that it also ends the caller's trace, and the caller holds the visit.
    """
    if not event_id.startswith(thread_id + ":"):
        raise ValueError("The event does not belong to this call")
    _, visit_id, attempt = thread_id.split(":")
    if session is None:
        with _session() as opened:
            try:
                with _trace(f"shramii_turn_{visit_id}", visit_id, thread_id):
                    return send_turn(thread_id, event_id, kind, value, opened)
            except ExtractionFailed:
                return _hold_unreadable(opened, thread_id, event_id)

    bookings, graph, config = session.bookings, session.graph, _config(thread_id)
    with bookings.call_lock(thread_id):  # a double click waits here, then finds the event processed
        saved = bookings.event(event_id)
        if saved and saved["processed_at"]:
            return _turn(session, thread_id, event_id, replayed=True)
        if saved is None:
            if bookings.visit(visit_id)["do_not_call"]:
                return {"status": "suppressed"}
            if bookings.thread_failed(thread_id) or graph.get_state(config).next in ((), ("await_human",)):
                return {"status": "ended"}
            state = graph.get_state(config).values
            kind, value = clean_input(kind, value, asks_time(state.get("pending"), state.get("check")))
            if kind == "text" and isinstance(session.model, _LazyModel):
                flags = guardrails.check(value)
                if not (flags["urgent"] or flags["opt_out"]):
                    settings.require("SARVAM_API_KEY")  # a missing key must not hold the visit
            saved = bookings.save_event(event_id, visit_id, int(attempt), kind, value)
        kind, value = saved["kind"], saved["value"]  # the first delivery is the one that counts

        pending = graph.get_state(config).next
        if pending and pending != ("wait_for_reply",):
            graph.invoke(None, config)  # finish a turn that stopped part way
        if bookings.event(event_id)["processed_at"] is None:
            if not _waiting(session, thread_id):
                raise RuntimeError(f"The call {thread_id} is not waiting for a reply")
            graph.invoke(Command(resume={"event_id": event_id, "kind": kind, "value": value},
                                 update={"trace_id": _trace_id()}), config)
        return _turn(session, thread_id, event_id, replayed=False)


def _trace(name: str, visit_id: str, thread_id: str | None = None):
    """Only mock identifiers go in. LangSmith groups dashboard turns by thread_id."""
    return ls.trace(name=name, run_type="chain", inputs={"visit_id": visit_id},
                    metadata={"thread_id": thread_id} if thread_id else None)


def run_call(visit_id: str = "V01", script: list | None = None, model=None, attempt: int = 1,
             faq=None, hang_up: bool = False, label: str = "") -> dict:
    """Deliver scripted events to one call attempt, under one trace. A rerun is a replay.

    status is "suppressed" or "out_of_date" (nothing saved), "failed" (model could not read a reply) or "ok".
    hang_up ends the call with silence if the agent's last words were "Anything else?".
    label is added to the trace name.
    """
    script = SCRIPTS[visit_id] if script is None else script
    turns: list[dict] = []
    with _session(model, faq) as s:
        thread_id = f"{s.bookings.demo_run()['run_id']}:{visit_id}:{attempt}"
        result = {"thread_id": thread_id, "trace_id": None, "turns": turns, "status": "ok"}
        event_id = None
        try:
            with _trace(f"shramii_call_{visit_id}{label}", visit_id) as trace:
                result["trace_id"] = _trace_id()
                refused = start_call(visit_id, attempt, s)["status"]
                if refused in ("suppressed", "out_of_date"):
                    return {**result, "status": refused}
                for number, (kind, value) in enumerate(script, 1):
                    event_id = f"{thread_id}:{number}"
                    turn = send_turn(thread_id, event_id, kind, value, s)
                    if turn["status"] != "ok":  # opted out, or the call is over
                        result["status"] = "suppressed" if turn["status"] == "suppressed" else "ok"
                        break
                    turns.append(turn)
                if hang_up and turns and turns[-1]["outcome"]["pending"] == "anything_else":
                    turns.append(send_turn(thread_id, f"{thread_id}:{len(turns) + 1}", "no_answer", "", s))
                mongo.send_outbox(s.bookings.conn, s.database)
                trace.end(outputs={"status": s.bookings.visit(visit_id)["status"]})
        except ExtractionFailed:
            # The error left the trace, so LangSmith shows it. Now hold the visit (SPEC section 11).
            turns.append(_hold_unreadable(s, thread_id, event_id, result["trace_id"]))
            result["status"] = "failed"
    return result


def _hold_unreadable(s: Session, thread_id: str, event_id: str, trace_id: str | None = None) -> dict:
    """SPEC section 11: hold the visit, open a ticket and mark the original event failed."""
    visit_id, state = thread_id.split(":")[1], s.graph.get_state(_config(thread_id)).values
    reason = f"{visit_id} reply could not be read after two attempts."
    proposal = {
        "action": "failed", "reason_code": "unreadable_reply", "reason": reason, "change": "hold",
        "say": ["unreadable"], "blocks_visit": True, "priority": "normal",
        "tickets": [{"reason_code": "unreadable_reply", "reason": reason, "priority": "normal",
                     "blocks_visit": True}],
    }
    event = s.bookings.event(event_id)
    s.bookings.commit_event(event_id, visit_id, proposal, {
        "thread_id": thread_id, "attempt": state["attempt"], "turn": state["turn"],
        "kind": event["kind"], "value": event["value"], "heard": state["heard"],
        "language": state["language"], "node": "detail_agent", "trace_id": trace_id,
    })
    mongo.send_outbox(s.bookings.conn, s.database)
    return {**_turn(s, thread_id, event_id, replayed=False), "extracted": None}


def resolve(handoff_id: int, action: str, event_id: str | None = None) -> dict:
    """A person's action on a ticket. Each new action gets a new event ID; a redelivery reuses it."""
    with _session() as (bookings, database, graph, _):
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
