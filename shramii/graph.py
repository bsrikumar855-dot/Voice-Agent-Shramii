"""The call as a LangGraph: calling agent, detail agent, decision agent, commit, human review.

Only wait_for_reply and await_human call interrupt(), and neither writes. Only the commit
nodes write, through BookingStore.commit_event.
"""

import re
from typing import TypedDict

from langgraph.graph import END, START, StateGraph
from langgraph.types import interrupt

from shramii import extraction, guardrails, handoffs, mongo, replies, words
from shramii.decision import asks_time, current_slot, decide, merge_reply


class CallState(TypedDict, total=False):
    visit_id: str
    attempt: int
    thread_id: str
    trace_id: str | None
    turn: int
    language: str
    key: str | None
    say: str                  # what the agent says next
    heard: str                # what the agent had said when the customer replied
    pending: str | None       # the question left open; None ends the call
    offered: list             # windows offered in the last reply
    counts: dict              # what has already been asked once
    event: dict               # {event_id, kind, value}
    flags: dict
    small_talk: str | None    # "hello", or the language that this reply asks for
    asked_language: bool      # the customer asked for the language, so a reply in English letters does not change it
    reply: dict | None        # the validated CustomerReply for this turn
    details: dict
    time: dict                # requested_window, time_phrase, other_day across turns
    faq: dict
    check: dict | None        # what a yes to the open yes/no question would do
    status: str
    address_on_file: bool
    decision: dict
    outcome: dict             # what the commit actually did


def build_graph(store, model, mongo_db, checkpointer, faq):
    def calling_agent(state: CallState):
        visit = store.visit(state["visit_id"])
        if visit["do_not_call"]:
            return {"say": "", "pending": None}
        slot = current_slot(state["visit_id"], store.slots(visit["service_date"]))
        language = words.reply_language("", None, visit["language"])
        return {"say": replies.opening(slot and slot["window_start"], language), "pending": "menu",
                "turn": 0, "time": {}, "check": None, "small_talk": None, "asked_language": False,
                "details": {k: visit[k] for k in ("appliance", "problem", "landmark") if visit[k]}, "counts": {},
                "offered": [], "language": language, "address_on_file": bool(visit["address"])}

    def wait_for_reply(state: CallState):
        event = interrupt({"say": state["say"]})
        return {"event": event, "heard": state["say"], "turn": state["turn"] + 1}

    def check_flags(state: CallState):
        event = state["event"]
        update = {"flags": {}, "reply": None, "faq": {}, "small_talk": None}
        if event["kind"] == "text":
            update["flags"] = {**guardrails.check(event["value"]),
                               "refrigerant": guardrails.is_refrigerant(event["value"])}
            update["language"] = words.reply_language(event["value"], None, state["language"])
            if not (update["flags"]["urgent"] or update["flags"]["opt_out"]):
                language = words.asks_for_language(event["value"])
                on_file = state["pending"] == "menu" and state["details"]  # a promoted visit gets its own yes/no question
                if language:
                    update.update(small_talk=language, asked_language=True,
                                  language=words.reply_language(event["value"], None, language) if language == "hi" else language)
                elif words.is_hello(event["value"]) and not state["counts"].get("hello") and not on_file:
                    update["small_talk"] = "hello"
        return update

    def detail_agent(state: CallState):
        visit = store.visit(state["visit_id"])
        slot = current_slot(state["visit_id"], store.slots(visit["service_date"]))
        said = state["event"]["value"]
        asked_time = asks_time(state["pending"], state.get("check"))
        spoken = said
        if asked_time and re.fullmatch(r"\d", said.strip()):  # alone, the AI takes "2" for the menu key
            spoken = f"{said.strip()} o'clock" if state["language"] == "en" else f"{said.strip()} baje"
        reply = extraction.extract(
            model, spoken, heard=state["heard"],
            booked=slot and slot["window_start"], offered=state.get("offered"),
        ).model_dump()
        details, time = merge_reply(state["details"], state["time"], reply, said, state.get("offered") or [],
                                    slot and slot["window_start"], asked_time)
        language = words.reply_language(said, None if state.get("asked_language") else reply["language"], state["language"])
        update = {"reply": reply, "details": details, "time": time, "language": language}
        if reply["question"]:
            try:
                # Their own words: the AI shortens a question to "price", which finds nothing.
                update["faq"] = faq.lookup(said, language)
            except Exception as error:  # SPEC section 11: keep the booking, open a non-blocking ticket
                update["faq"] = {"failed": True, "evidence": {"question": said, "choice": None,
                                                              "reason": f"failed: {type(error).__name__}"}}
        return update

    def decision_agent(state: CallState):
        visit = store.visit(state["visit_id"])
        decision = decide({**state, "status": visit["status"]}, store.slots(visit["service_date"]))
        return {"decision": decision.as_dict()}

    def commit(state: CallState):
        event, decision, flags = state["event"], state["decision"], state["flags"]
        # A rule answered before the AI could tell English from Hinglish, so say it in both.
        both = (flags.get("urgent") or flags.get("opt_out")) and state["language"] not in ("hi", "ta")
        outcome = store.commit_event(
            event["event_id"], state["visit_id"], {**decision, "details": state["details"]},
            {"thread_id": state["thread_id"], "attempt": state["attempt"], "turn": state["turn"],
             "kind": event["kind"], "value": event["value"], "heard": state["heard"],
             "reply": state.get("reply"), "language": replies.BOTH if both else state["language"],
             "node": "decision_agent",
             "trace_id": state.get("trace_id"), "faq_answer": (state.get("faq") or {}).get("answer"),
             "faq": (state.get("faq") or {}).get("evidence")},
        )
        mongo.send_outbox(store.conn, mongo_db)
        # Everything the customer hears next comes from what was committed.
        update = {"outcome": outcome, "say": outcome["reply"], "pending": outcome["pending"],
                  "offered": outcome["offered"], "counts": outcome["counts"] or {}, "key": outcome["key"],
                  "check": outcome.get("check")}
        time = dict(state["time"])
        if decision.get("agreed_window"):  # settled by the yes/no question
            time.update(requested_window=decision["agreed_window"], time_phrase=event["value"])
        if decision.get("forget_day"):
            time["other_day"] = None
        update["time"] = time
        return update

    def await_human(state: CallState):
        blocking = [t["handoff_id"] for t in state["outcome"]["tickets"] if t["blocks_visit"]]
        return {"event": interrupt({"handoffs": blocking})}

    def apply_resolution(state: CallState):
        outcome = handoffs.apply(store, mongo_db, state["event"]["event_id"], state.get("trace_id"))
        return {"outcome": outcome, "say": outcome["reply"]}

    def after_calling(state: CallState):
        return "wait_for_reply" if state["pending"] else END

    def after_flags(state: CallState):
        flags = state["flags"]
        if flags.get("urgent") or flags.get("opt_out") or state["event"]["kind"] != "text" or state.get("small_talk"):
            return "decision_agent"  # keys, silence, rule matches and small talk never reach the model
        return "detail_agent"

    def after_commit(state: CallState):
        if any(t["blocks_visit"] for t in state["outcome"]["tickets"]):
            return "await_human"
        return "wait_for_reply" if state["pending"] else END

    graph = StateGraph(CallState)
    for node in (calling_agent, wait_for_reply, check_flags, detail_agent, decision_agent, commit,
                 await_human, apply_resolution):
        graph.add_node(node.__name__, node)
    graph.add_edge(START, "calling_agent")
    graph.add_conditional_edges("calling_agent", after_calling, ["wait_for_reply", END])
    graph.add_edge("wait_for_reply", "check_flags")
    graph.add_conditional_edges("check_flags", after_flags, ["detail_agent", "decision_agent"])
    graph.add_edge("detail_agent", "decision_agent")
    graph.add_edge("decision_agent", "commit")
    graph.add_conditional_edges("commit", after_commit, ["wait_for_reply", "await_human", END])
    graph.add_edge("await_human", "apply_resolution")
    graph.add_edge("apply_resolution", END)
    return graph.compile(checkpointer=checkpointer)
