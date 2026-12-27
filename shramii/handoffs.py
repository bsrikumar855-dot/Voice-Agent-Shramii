"""A person's decision on a ticket, applied through the same commit function as a call."""

import json

from shramii import mongo

# What a person may do, by kind of ticket.
CHANGES = {"confirm": "confirm", "confirm_safe": "confirm", "cancel": "cancel", "keep_held": "none",
           "close": "none"}


def allowed_actions(ticket: dict) -> list[str]:
    if not ticket["blocks_visit"]:
        return ["close"]
    if ticket["reason_code"] == "opt_out":
        return ["cancel", "keep_held"]
    if ticket["reason_code"] == "urgent_opt_out":
        return ["cancel", "keep_held"]
    if ticket["priority"] == "urgent":
        return ["confirm_safe", "cancel", "keep_held"]
    return ["confirm", "cancel", "keep_held"]


def apply(store, mongo_db, event_id: str, trace_id: str | None = None) -> dict:
    """Commit a saved human_resolution event. Its value names the ticket and the action."""
    event = store.event(event_id)
    request = json.loads(event["value"])
    action = request["action"]
    ticket = store.ticket(request["handoff_id"])
    visit = store.visit(event["visit_id"])
    proposal = {
        "action": f"person_{action}", "reason_code": "human_resolution",
        "reason": f"{event['visit_id']} {action} by a person on ticket {request['handoff_id']}.",
        "change": CHANGES[action], "resolve": request, "priority": ticket["priority"],
        "blocks_visit": False, "say": [],
    }
    outcome = store.commit_event(event_id, event["visit_id"], proposal, {
        "thread_id": ticket["thread_id"], "kind": "human_resolution", "value": event["value"],
        "language": visit["language"], "node": "human_review", "trace_id": trace_id,
    })
    mongo.send_outbox(store.conn, mongo_db)
    return outcome
