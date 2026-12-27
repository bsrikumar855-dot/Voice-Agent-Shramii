"""Booking rules. Pure: no database, no model, no clock.

Gate 1 handles one rule, a complete confirmation (SPEC.md section 4, rule 13).
"""

from dataclasses import asdict, dataclass

NOT_BUILT = "hold: not built yet"


@dataclass(frozen=True)
class Decision:
    action: str
    reason_code: str
    reason: str
    priority: str = "normal"
    blocks_visit: bool = False

    def as_dict(self) -> dict:
        return asdict(self)


HOLD = Decision("hold", "not_built", NOT_BUILT, blocks_visit=True)


def current_slot(visit_id: str, slots: list[dict]) -> dict | None:
    return next((s for s in slots if s["visit_id"] == visit_id), None)


def decide(state: dict, slots: list[dict]) -> Decision:
    reply = state.get("reply") or {}
    details = state.get("details") or {}
    flags = state.get("flags") or {}
    slot = current_slot(state["visit_id"], slots)

    urgent = flags.get("urgent") or reply.get("urgent")
    opt_out = flags.get("opt_out") or reply.get("opt_out")
    # A time is agreed if it names the booked window, or no time was mentioned.
    time_agreed = slot is not None and (
        reply.get("requested_window") == slot["window_start"]
        or (reply.get("requested_window") is None and not reply.get("time_phrase"))
    )
    complete = (
        state.get("key") == "1"
        and not urgent
        and not opt_out
        and reply.get("intent") in ("confirm", "give_details")
        and not reply.get("question")
        and not reply.get("other_day")
        and details.get("appliance")
        and details.get("problem")
        and (details.get("landmark") or state.get("address_on_file"))
        and time_agreed
    )
    if not complete:
        return HOLD
    return Decision(
        "confirm",
        "details_complete",
        f"{state['visit_id']} confirmed at {slot['window_start']}: customer pressed 1 and gave complete details.",
    )
