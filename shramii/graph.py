"""The call as a LangGraph: calling agent, detail agent, decision agent, commit.

Only wait_for_reply calls interrupt(), and it writes nothing. Only commit writes.
"""

from typing import TypedDict

from langgraph.graph import END, START, StateGraph
from langgraph.types import interrupt

from shramii import extraction, guardrails, mongo
from shramii.decision import current_slot, decide

MENU = "Press 1 to confirm tomorrow's visit, 2 to cancel, 3 to reschedule."
ASK_DETAILS = "Thank you. What is the problem, what is nearby, and what time suits you?"
ON_HOLD = {
    "en": "I have put this visit on hold. A person will check it.",
    "hinglish": "Maine yeh visit hold par rakhi hai. Hamari team isko check karegi.",
    "hi": "मैंने यह विज़िट होल्ड पर रखी है। हमारी टीम इसे देखेगी।",
}
CONFIRMED = {
    "en": "Your visit is confirmed for {time} tomorrow.",
    "hinglish": "Aapki visit kal {time} baje ke liye confirm ho gayi hai.",
    "hi": "आपकी विज़िट कल {time} बजे के लिए पक्की हो गई है।",
}


class CallState(TypedDict, total=False):
    visit_id: str
    attempt: int
    thread_id: str
    trace_id: str | None
    turn: int
    key: str | None
    say: str             # what the agent says next
    heard: str           # what the agent had said when the customer replied
    event: dict          # {event_id, kind, value}
    flags: dict
    reply: dict | None   # the validated CustomerReply
    details: dict
    address_on_file: bool
    decision: dict
    node: str            # which agent decided, for the log


def build_graph(store, model, mongo_db, checkpointer):
    def calling_agent(state: CallState):
        visit = store.visit(state["visit_id"])
        if visit["do_not_call"]:
            return {"say": "", "decision": {"action": "suppressed"}}
        return {"say": MENU, "turn": 0, "details": {}, "address_on_file": bool(visit["address"])}

    def wait_for_reply(state: CallState):
        event = interrupt({"say": state["say"]})
        return {"event": event, "heard": state["say"], "turn": state["turn"] + 1}

    def check_flags(state: CallState):
        event = state["event"]
        flags = guardrails.check(event["value"]) if event["kind"] == "text" else {"urgent": False, "opt_out": False}
        return {"flags": flags, "reply": None}

    def acknowledge_key(state: CallState):
        """Calling agent: key 1 is acknowledged and leads to the detail questions."""
        decision = {"action": "ask_details", "reason_code": "key_1",
                    "reason": f"{state['visit_id']} pressed 1; ask for details.",
                    "priority": "normal", "blocks_visit": False}
        return {"key": "1", "decision": decision, "say": ASK_DETAILS, "node": "calling_agent"}

    def detail_agent(state: CallState):
        reply = extraction.extract(model, state["event"]["value"]).model_dump()
        details = dict(state["details"])
        details.update({k: reply[k] for k in ("appliance", "problem", "landmark") if reply[k]})
        return {"reply": reply, "details": details}

    def decision_agent(state: CallState):
        visit = store.visit(state["visit_id"])
        slots = store.slots(visit["service_date"])
        decision = decide(state, slots)
        language = (state.get("reply") or {}).get("language") or "en"
        if decision.action == "confirm":
            say = CONFIRMED[language].format(time=current_slot(state["visit_id"], slots)["window_start"])
        else:
            say = ON_HOLD[language]
        return {"decision": decision.as_dict(), "say": say, "node": "decision_agent"}

    def commit(state: CallState):
        event, decision, reply = state["event"], state["decision"], state.get("reply")
        visit = store.visit(state["visit_id"])
        slot = current_slot(state["visit_id"], store.slots(visit["service_date"])) or {}
        turn = {"order": state["turn"], "agent": state["heard"], "kind": event["kind"], "reply": event["value"],
                "extracted": reply, "language": (reply or {}).get("language"), "agent_reply": state["say"]}
        call_doc = {"thread_id": state["thread_id"], "visit_id": state["visit_id"],
                    "attempt": state["attempt"], "event_id": event["event_id"], "turn": turn}
        log_doc = {
            "_id": event["event_id"], "visit_id": state["visit_id"], "thread_id": state["thread_id"],
            **decision,
            "route": "human" if decision["blocks_visit"] else state["node"],
            "faq_entry": None, "trace_id": state.get("trace_id"),
            "requested_slot": (reply or {}).get("requested_window"), "slots_offered": [],
            "customer_choice": event["value"] if event["kind"] == "key" else (reply or {}).get("intent"),
            "technician": slot.get("technician"), "waitlist_promoted": None,
        }
        store.commit_event(event["event_id"], state["visit_id"], decision, state["details"],
                           [("calls", call_doc), ("decision_logs", log_doc)])
        mongo.send_outbox(store.conn, mongo_db)
        return {}

    def after_calling(state: CallState):
        return END if state.get("decision", {}).get("action") == "suppressed" else "wait_for_reply"

    def after_flags(state: CallState):
        event, flags = state["event"], state["flags"]
        if flags["urgent"] or flags["opt_out"]:
            return "decision_agent"  # rules already matched: never send this to the model
        if event["kind"] == "key" and event["value"] == "1" and not state.get("key"):
            return "acknowledge_key"
        if event["kind"] == "text" and state.get("key") == "1":
            return "detail_agent"
        return "decision_agent"

    def after_commit(state: CallState):
        return "wait_for_reply" if state["decision"]["action"] == "ask_details" else END

    graph = StateGraph(CallState)
    for node in (calling_agent, wait_for_reply, check_flags, acknowledge_key, detail_agent, decision_agent, commit):
        graph.add_node(node.__name__, node)
    graph.add_edge(START, "calling_agent")
    graph.add_conditional_edges("calling_agent", after_calling, ["wait_for_reply", END])
    graph.add_edge("wait_for_reply", "check_flags")
    graph.add_conditional_edges("check_flags", after_flags, ["acknowledge_key", "detail_agent", "decision_agent"])
    graph.add_edge("acknowledge_key", "commit")
    graph.add_edge("detail_agent", "decision_agent")
    graph.add_edge("decision_agent", "commit")
    graph.add_conditional_edges("commit", after_commit, ["wait_for_reply", END])
    return graph.compile(checkpointer=checkpointer)
