"""Booking rules (SPEC.md section 4). Pure: no database, no model, no clock.

decide() proposes. store.commit_event applies the proposal and may refuse or change it,
so nothing here is said to the customer until the commit reports what happened.
"""

import re
from dataclasses import asdict, dataclass, field

MAX_TURNS = 8

# Words that can tell two offered times apart. "theek hai" and "ok" cannot.
_CHOICE = re.compile(
    r"[0-9०-९]|\b(nine|eleven|two|four|nau|gyarah|do|char|chaar|first|second|former|latter|earlier|later|same|keep|move|"
    r"current|morning|afternoon|evening|subah|dopahar|shaam|pehle|pehla|pahle|pahla|baad|wahi|rakh\w*|badal\w*)\b"
    r"|नौ|ग्यारह|दो|चार|पहले|पहला|बाद|वही|सुबह|दोपहर|शाम|रख|बदल"
)


def names_a_choice(words: str) -> bool:
    """Whether the customer's own words could pick between two times."""
    return bool(_CHOICE.search(words.lower()))


@dataclass
class Decision:
    action: str                       # label for the log
    reason_code: str
    reason: str
    change: str = "none"              # none, confirm, withdraw, move, cancel or hold
    window: str | None = None         # target of a move
    agreed_window: str | None = None  # accepted by "yes" without naming it
    pending: str | None = None        # the question left open; None ends the call
    offered: list = field(default_factory=list)
    say: list = field(default_factory=list)   # reply template names
    tickets: list = field(default_factory=list)
    do_not_call: bool = False
    priority: str = "normal"
    blocks_visit: bool = False
    key: str | None = None
    counts: dict = field(default_factory=dict)

    def as_dict(self) -> dict:
        return asdict(self)


def ticket(reason_code: str, reason: str, blocks: bool = True, priority: str = "normal") -> dict:
    return {"reason_code": reason_code, "reason": reason, "priority": priority, "blocks_visit": blocks}


def current_slot(visit_id: str, slots: list[dict]) -> dict | None:
    return next((s for s in slots if s["visit_id"] == visit_id), None)


def open_windows(slots: list[dict]) -> list[str]:
    return sorted({s["window_start"] for s in slots if s["visit_id"] is None})


def merge_reply(details: dict, time: dict, reply: dict) -> tuple[dict, dict]:
    """Keep what was said before unless the customer replaces or withdraws it."""
    details = {**details, **{k: reply[k] for k in ("appliance", "problem", "landmark") if reply.get(k)}}
    time = dict(time)
    if reply.get("intent") in ("cancel", "not_available"):
        time.update(time_phrase=None, requested_window=None)
    if reply.get("time_phrase"):
        # A new phrase replaces the old window, even when it is vague (null).
        time.update(time_phrase=reply["time_phrase"], requested_window=reply.get("requested_window"))
    if reply.get("other_day"):
        time["other_day"] = reply["other_day"]
    return details, time


class _Turn:
    """One customer turn: the inputs and small helpers for building the decision."""

    def __init__(self, state: dict, slots: list[dict]):
        self.visit_id = state["visit_id"]
        self.kind = state["event"]["kind"]
        self.value = state["event"]["value"]
        self.pending = state.get("pending") or "menu"
        self.key = state.get("key")
        self.status = state.get("status", "booked")
        self.turn = state.get("turn", 1)
        self.attempt = state.get("attempt", 1)
        self.offered = state.get("offered") or []
        self.reply = state.get("reply") or {}
        self.time = state.get("time") or {}
        self.details = state.get("details") or {}
        self.address_on_file = state.get("address_on_file")
        self.counts = dict(state.get("counts") or {})
        slot = current_slot(self.visit_id, slots)
        self.current = slot["window_start"] if slot else None
        self.open = open_windows(slots)

    def make(self, action: str, reason: str, **fields) -> Decision:
        fields.setdefault("key", self.key)
        return Decision(action, fields.pop("reason_code", action), f"{self.visit_id} {reason}",
                        counts=self.counts, **fields)

    def first_time(self, counter: str) -> bool:
        """True once per counter: each unresolved issue is asked about one time."""
        if self.counts.get(counter):
            return False
        self.counts[counter] = 1
        return True

    def hold(self, reason_code: str, reason: str, say: str = "hold") -> Decision:
        return self.make("hold", reason, reason_code=reason_code, change="hold", say=[say],
                         tickets=[ticket(reason_code, f"{self.visit_id} {reason}")], blocks_visit=True)

    def withdraw(self) -> str:
        return "withdraw" if self.status == "confirmed" else "none"

    def cancel(self, why: str) -> Decision:
        return self.make("cancel", f"cancelled: {why}.", change="cancel", say=["cancelled"])

    def keep_asking(self) -> Decision:
        """Leave the booking alone and put the open question again."""
        prompt = {"menu": "menu", "details": "ask_details", "cancel_check": "cancel_check",
                  "cancel_or_reschedule": "cancel_or_reschedule", "time_choice": "offer_time",
                  "release": "ask_release", "anything_else": "anything_else"}[self.pending]
        return self.make("answer_and_resume", "asked a question; the pending step is unchanged.",
                         pending=self.pending, offered=self.offered, say=[prompt])


def _safety(t: _Turn, urgent: bool, opt_out: bool, gas: bool) -> Decision:
    code = "urgent_opt_out" if urgent and opt_out else "urgent" if urgent else "opt_out"
    why = {"urgent": "reported a safety hazard", "opt_out": "asked not to be called again",
           "urgent_opt_out": "reported a safety hazard and asked not to be called again"}[code]
    say = (["urgent_gas" if gas else "urgent"] if urgent else []) + (["opt_out"] if opt_out else [])
    priority = "urgent" if urgent else "normal"
    return t.make("hold", f"{why}.", reason_code=code, change="hold", say=say, do_not_call=opt_out,
                  priority=priority, blocks_visit=True,
                  tickets=[ticket(code, f"{t.visit_id} {why}.", priority=priority)])


def _silence(t: _Turn) -> Decision:
    if t.pending == "cancel_check":
        return t.cancel("key 2 and no objection")
    if t.turn == 1:  # the call was never answered
        if t.attempt == 1:
            return t.make("retry", "did not answer; call once more later.", reason_code="no_answer")
        return t.hold("no_answer", "did not answer twice.")
    if t.pending == "anything_else":
        return t.make("call_ended", "had nothing more to say.")
    return t.hold("call_dropped", "stopped answering before the request was clear.")


def _keypress(t: _Turn) -> Decision:
    if t.value == "2":
        return t.make("check_cancel", "pressed 2; check for a mistake before cancelling.",
                      pending="cancel_check", say=["cancel_check"], key="2")
    if t.value in ("1", "3"):
        if t.value == "1" and t.status == "confirmed":
            return t.make("already_confirmed", "pressed 1 again.", pending="anything_else",
                          say=["already_confirmed", "anything_else"], key="1")
        return t.make("ask_details", f"pressed {t.value}; ask for details.", reason_code=f"key_{t.value}",
                      pending="details", say=["ask_details"], key=t.value)
    if t.first_time("wrong_key"):
        return t.make("repeat_menu", f"pressed {t.value}; repeat the menu once.", reason_code="wrong_key",
                      pending="menu", say=["wrong_key", "menu"])
    return t.hold("wrong_key", "pressed a wrong key twice.")


def _text(t: _Turn) -> Decision:
    reply = t.reply
    intent = reply.get("intent", "unclear")
    new_details = any(reply.get(k) for k in ("appliance", "problem", "landmark"))
    new_time = bool(reply.get("time_phrase") or reply.get("other_day"))
    question_only = intent == "question" and not new_details and not new_time

    if t.pending == "release":
        if question_only:
            return t.keep_asking()
        if intent == "cancel":
            decision = t.cancel("agreed to release the slot for another day")
            day = t.time.get("other_day") or "another day"
            decision.tickets = [ticket("rebooking", f"{t.visit_id} wants {day}: book again.", blocks=False)]
            decision.say = ["released"]
            return decision
        return t.hold("release_unclear", "did not agree to release the slot; another day is unresolved.")

    if intent == "cancel":  # "cancel it" in words needs no second check
        return t.cancel("the customer said so")

    if t.pending == "cancel_check":
        if question_only:
            return t.keep_asking()
        if intent not in ("confirm", "reschedule", "give_details") and not new_time:
            return t.cancel("key 2 and no objection")
        t.key = "3" if intent == "reschedule" or new_time else "1"
        if intent == "confirm" and not new_time:
            if t.status == "confirmed":
                return t.make("kept", "objected to the cancellation.", pending="anything_else",
                              say=["kept", "anything_else"])
            return t.make("kept", "objected to the cancellation.", pending="details", say=["kept", "ask_details"])

    if question_only:
        return t.keep_asking()

    if reply.get("other_day"):
        return t.make("ask_release", f"asked for {reply['other_day']}; ask about releasing tomorrow.",
                      reason_code="other_day", change=t.withdraw(), pending="release", say=["ask_release"])

    if intent == "not_available":
        if t.first_time("cancel_or_reschedule"):
            return t.make("cancel_or_reschedule", "will not be home; ask cancel or reschedule.",
                          reason_code="not_available", change=t.withdraw(), pending="cancel_or_reschedule",
                          say=["cancel_or_reschedule"])
        return t.hold("not_available", "will not be home and has not chosen.")

    if t.pending == "cancel_or_reschedule" and intent != "reschedule" and not reply.get("time_phrase"):
        return t.hold("cancel_or_reschedule_unclear", "did not choose between cancel and reschedule.")

    nothing_new = not new_details and not new_time
    if t.pending == "anything_else" and nothing_new and intent in ("confirm", "unclear", "give_details"):
        return t.make("call_ended", "had nothing more to say.", say=["goodbye"])
    if intent == "unclear" and nothing_new and t.pending != "time_choice":
        if t.first_time("unclear"):
            decision = t.keep_asking()
            decision.action = decision.reason_code = "ask_again"
            decision.say = ["not_understood", *decision.say]
            return decision
        return t.hold("unclear", "stayed unclear after being asked again.")

    if t.pending == "menu":
        t.key = "3" if intent == "reschedule" else "1"
    return _schedule(t, intent)


def _schedule(t: _Turn, intent: str) -> Decision:
    """Rules 7 to 9, 13 and 14: which time, whether it is open, and whether details are complete."""
    reply = t.reply
    agreed = None
    if t.pending == "time_choice":
        # Only this reply counts: an earlier window must not be reused after an offer.
        window = reply.get("requested_window")
        if window and len(t.offered) > 1 and not names_a_choice(t.value):
            window = None  # the model chose for the customer
        if not window and not reply.get("time_phrase") and intent == "confirm" and len(t.offered) == 1:
            window = agreed = t.offered[0]
        if not window:
            return t.hold("vague_time", "did not pick one of the offered times.")
        vague = False
    else:
        window = t.time.get("requested_window")
        vague = bool(t.time.get("time_phrase")) and not window
    if t.time.get("other_day"):
        return t.hold("other_day", f"asked for {t.time['other_day']} and it is unresolved.")

    complete = bool(t.details.get("appliance") and t.details.get("problem")
                    and (t.details.get("landmark") or t.address_on_file))
    keep_or_move = [t.current, *[w for w in t.open if w != t.current]]

    if vague:
        if not t.first_time("time"):
            return t.hold("vague_time", f"gave no clear time (“{t.time['time_phrase']}”).")
        return t.make("offer_times", "gave a vague time; offer real openings.", reason_code="vague_time",
                      change=t.withdraw(), pending="time_choice", offered=keep_or_move,
                      say=["offer_keep_or_move" if len(keep_or_move) > 1 else "offer_keep_only"])

    if window and window != t.current and window not in t.open:
        if not t.first_time("time"):
            return t.hold("window_full", f"asked for {window}, which is full, and no other time was agreed.")
        return t.make("offer_times", f"asked for {window}, which is full.", reason_code="window_full",
                      change=t.withdraw(), pending="time_choice", offered=t.open or [t.current],
                      say=["window_full" if t.open else "window_full_none"], window=window)

    wants_another = not window and (t.key == "3" or intent == "reschedule")
    if not complete:
        if not t.first_time("details"):
            return t.hold("missing_details", "did not give the appliance, problem and place.")
        return t.make("ask_missing", "details are incomplete; ask once.", reason_code="missing_details",
                      change=t.withdraw() if wants_another or (window and window != t.current) else "none",
                      pending="details", say=["ask_missing"])

    if wants_another:
        if not t.first_time("time"):
            return t.hold("vague_time", "did not say which time to move to.")
        return t.make("offer_times", "wants another time; offer openings.", reason_code="ask_time",
                      change=t.withdraw(), pending="time_choice", offered=keep_or_move, say=["offer_time"])

    if window and window != t.current:
        return t.make("move", f"moves to {window}.", change="move", window=window, agreed_window=agreed,
                      pending="anything_else", say=["moved", "anything_else"])
    return t.make("confirm", f"confirmed at {t.current}: details are complete.", reason_code="details_complete",
                  change="confirm", agreed_window=agreed, pending="anything_else",
                  say=["confirmed", "anything_else"])


def decide(state: dict, slots: list[dict]) -> Decision:
    t = _Turn(state, slots)
    flags, reply = state.get("flags") or {}, t.reply

    # (a) opt-out and urgent come first, from the rules or from the model
    urgent = bool(flags.get("urgent") or reply.get("urgent"))
    opt_out = bool(flags.get("opt_out") or reply.get("opt_out") or reply.get("intent") == "opt_out")
    if urgent or opt_out:
        return _safety(t, urgent, opt_out, bool(flags.get("gas")))

    if t.kind == "no_answer":
        return _silence(t)
    if t.kind == "key":
        return _keypress(t)

    # (c) the booking change, then (b) the question is added in front of the reply
    decision = _text(t)
    question, faq = reply.get("question"), state.get("faq") or {}
    if question:
        if faq.get("answer"):
            decision.say = ["faq_answer", *decision.say]
        else:
            code = "faq_failed" if faq.get("failed") else "faq_unknown"
            decision.tickets = [*decision.tickets, ticket(code, f"{t.visit_id} asked: {question}", blocks=False)]
            decision.say = ["question_unknown", *decision.say]

    # Eight turns without a result goes to a person.
    if t.turn >= MAX_TURNS and decision.pending not in (None, "anything_else"):
        asked = [x for x in decision.tickets if not x["blocks_visit"]]
        decision = t.hold("turn_limit", f"is still unresolved after {MAX_TURNS} turns.")
        decision.tickets += asked
    return decision
