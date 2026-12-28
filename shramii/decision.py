"""Booking rules (SPEC.md section 4). Pure: no database, no model, no clock.

decide() proposes. store.commit_event applies the proposal and may refuse or change it,
so nothing here is said to the customer until the commit reports what happened.
"""

from dataclasses import asdict, dataclass, field

from shramii import words

MAX_TURNS = 8


@dataclass
class Decision:
    action: str                       # label for the log
    reason_code: str
    reason: str
    change: str = "none"              # none, confirm, withdraw, move, cancel or hold
    window: str | None = None         # target of a move
    agreed_window: str | None = None  # settled by a yes/no question; remembered for later turns
    check: dict | None = None         # what a "yes" to the open yes/no question would do
    forget_day: bool = False          # the customer went back to tomorrow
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


def read_times(reply: dict, said: str, asked_time: bool) -> tuple[set[str], set[str]]:
    """A bare number is a time only if we just asked about one, or the model also found one."""
    return words.read_times(said, bare=bool(asked_time or reply.get("requested_window") or reply.get("time_phrase")))


def check_time(reply: dict, said: str, offered: list, current: str | None,
               asked_time: bool = False) -> tuple[str | None, dict | None]:
    """Compare the model's window with the customer's own words.

    Returns the window both support, or a doubt: {"window": the one to ask about, or None}.
    """
    window, vague = reply.get("requested_window"), reply.get("time_phrase")
    wanted, refused = read_times(reply, said, asked_time)
    if wanted == {words.UNKNOWN}:
        return None, None  # an hour we never visit at: treated as a vague time
    if wanted:
        named = next(iter(wanted)) if len(wanted) == 1 else None
        if window and window == named and not (window in offered and words.is_plain_no(said)):
            return window, None
        return None, {"window": named or (window if window in wanted else None)}
    if window in refused or (window and words.is_plain_no(said)):
        return None, {"window": None}
    accepts = words.is_clear_yes(said)
    if len(offered) == 1 and accepts and (window == offered[0] or (
            not window and not vague and reply.get("intent") == "confirm")):
        return offered[0], None
    if window and window == current and accepts and not offered:
        return window, None
    if window == current and not offered and not vague:
        return None, None  # the model only repeated the booking
    return None, {"window": window} if window else None


def merge_reply(details: dict, time: dict, reply: dict, said: str, offered: list,
                current: str | None, asked_time: bool = False) -> tuple[dict, dict]:
    """Keep what was said before unless the customer replaces or withdraws it.

    A window is only remembered when the customer's words support it.
    """
    details = {**details, **{k: reply[k] for k in ("appliance", "problem", "landmark") if reply.get(k)}}
    time = dict(time)
    if reply.get("intent") in ("cancel", "not_available"):
        time.update(time_phrase=None, requested_window=None)
    window, doubt = check_time(reply, said, offered, current, asked_time)
    if doubt:
        time.update(time_phrase=None, requested_window=None)  # the yes/no question settles it
    elif window or reply.get("time_phrase") or read_times(reply, said, asked_time)[0]:
        # A new phrase replaces the old window, even when it is vague (null).
        time.update(time_phrase=reply.get("time_phrase") or said, requested_window=window)
    if reply.get("other_day"):
        time["other_day"] = reply["other_day"]
    return details, time


def asks_time(pending: str | None, check: dict | None) -> bool:
    """Whether the agent's last sentence offered or asked for a time."""
    return pending == "time_choice" or (pending == "check" and (check or {}).get("change") in ("time", "keep"))


LANGUAGE_NAMES = {"en": "English", "hi": "Hindi", "ta": "Tamil"}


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
        self.check = state.get("check") or {}
        asked = asks_time(self.pending, self.check)
        self.wanted, self.refused = read_times(self.reply, self.value, asked)
        self.window, self.doubt = check_time(self.reply, self.value, self.offered, self.current, asked) \
            if self.kind == "text" and self.reply else (None, None)
        self.new_details = any(self.reply.get(k) for k in ("appliance", "problem", "landmark"))
        # Free text confirms only with support in the words. Keys and answered questions are clear.
        self.agreed = self.kind != "text" or bool(self.window or self.new_details or words.is_clear_yes(self.value))
        if self.pending == "landmark" and not self.reply.get("landmark"):  # "kya bola?" and "nahi" are not a yes
            self.agreed = bool(self.window or words.is_only_yes(self.value, keeping=True) or (
                words.is_clear_yes(self.value) and self.reply.get("intent") == "confirm"))

    @property
    def complete(self) -> bool:
        """A landmark is optional when an address is on file, but it is asked for once."""
        return bool(self.details.get("appliance") and self.details.get("problem")
                    and (self.details.get("landmark") or self.address_on_file))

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

    def words(self) -> str:
        """What the customer just said, short enough for a one-line reason."""
        said = " ".join(self.value.split())
        return f"“{said[:117] + '...' if len(said) > 120 else said}”"

    def hold(self, reason_code: str, reason: str, say: str = "hold") -> Decision:
        if self.kind == "text":
            reason = f"{reason} They said: {self.words()}"
        return self.make("hold", reason, reason_code=reason_code, change="hold", say=[say],
                         tickets=[ticket(reason_code, f"{self.visit_id} {reason}")], blocks_visit=True)

    def withdraw(self) -> str:
        return "withdraw" if self.status == "confirmed" else "none"

    def cancel(self, why: str) -> Decision:
        return self.make("cancel", f"cancelled: {why}.", change="cancel", say=["cancelled"])

    def detail_question(self) -> str:
        """One thing at a time: the first detail that is still missing."""
        if not self.details.get("appliance") and not self.details.get("problem"):
            return "ask_details"
        return "ask_problem" if self.details.get("appliance") else "ask_appliance"

    def landmark_question(self, new_time: bool) -> str:
        """Together with "is this time okay?", unless a time is already known or is asked next."""
        return "ask_landmark" if new_time or self.time.get("time_phrase") else "ask_landmark_and_time"

    def keep_asking(self) -> Decision:
        """Leave the booking alone and put the open question again."""
        prompt = {"menu": "menu", "details": self.detail_question(),
                  "landmark": self.landmark_question(self.key == "3"), "cancel_check": "cancel_check",
                  "cancel_or_reschedule": "cancel_or_reschedule", "time_choice": "offer_time",
                  "release": "ask_release", "anything_else": "anything_else",
                  "check": self.check.get("say")}[self.pending]
        return self.make("answer_and_resume", "asked a question; the pending step is unchanged.",
                         pending=self.pending, offered=self.offered, say=[prompt], check=self.check or None)

    def small_talk(self, asked: str) -> Decision:
        """A greeting or a request for a language: the open question again, and nothing else changes."""
        decision = self.keep_asking()
        decision.action, decision.reason_code = "repeat_question", asked
        if asked == "hello":
            self.first_time("hello")  # the second one is handled like any other reply
            decision.reason = f"{self.visit_id} said hello; the open question is repeated."
        else:
            decision.reason = f"{self.visit_id} asked to speak {LANGUAGE_NAMES[asked]}; the open question is repeated."
            decision.say = ["greeting" if self.pending == "menu" else "language_ok", *decision.say]
        return decision

    def offer_openings(self) -> Decision:
        openings = [self.current, *[w for w in self.open if w != self.current]]
        return self.make("offer_times", "wants another time; offer openings.", reason_code="ask_time",
                         change=self.withdraw(), pending="time_choice", offered=openings, say=["offer_time"])

    def is_full(self, window: str | None) -> bool:
        return bool(window) and window != self.current and window not in self.open

    def say_full(self, window: str) -> Decision:
        """Offer what is open instead. Never ask "do you want 9?" about a time we cannot give."""
        if not self.first_time("full"):
            return self.hold("window_full", f"asked for {window}, which is full, and no other time was agreed.")
        others = [w for w in self.open if w != self.current]
        return self.make("offer_times", f"asked for {window}, which is full.", reason_code="window_full",
                         change=self.withdraw(), pending="time_choice", offered=others or [self.current],
                         say=["window_full" if others else "window_full_none"], window=window)

    def ask_again(self) -> Decision:
        decision = self.keep_asking()
        decision.action = decision.reason_code = "ask_again"
        decision.reason = f"{self.visit_id} was not understood; ask once more."
        decision.say = ["not_understood", *decision.say]
        return decision

    def ask_check(self, change: str, window: str | None = None) -> Decision:
        """The model and the customer's words disagree: one yes/no question, and nothing changes."""
        if change == "time" and self.is_full(window):
            if window in self.wanted:
                return self.say_full(window)
            change = "keep"  # only the AI said that time, so ask about the one they have
        say = {"time": "check_time", "keep": "check_keep", "cancel": "check_cancel", "release": "ask_release"}[change]
        if not self.first_time("check"):
            return self.hold("unclear_check", "gave an answer that could not be confirmed.")
        doubt = {"time": f"wants {window}", "keep": f"wants to keep {self.current}", "cancel": "wants to cancel",
                 "release": "wants to give up tomorrow's slot"}[change]
        return self.make("check", f"may not have meant it, so asked yes or no: {doubt}? They said: {self.words()}",
                         reason_code=f"check_{change}", pending="check", say=[say],
                         check={"change": change, "window": window, "say": say}, offered=self.offered)

    def kept(self) -> Decision:
        """An objection to a cancellation: nothing is cancelled."""
        if self.status == "confirmed":
            pending, ask = "anything_else", "anything_else"
        elif self.complete:
            pending, ask = "menu", "menu"  # details are on file, so do not ask for them again
        else:
            pending, ask = "details", "ask_details"
        return self.make("kept", "does not want to cancel.", pending=pending, say=["kept", ask], key="1")

    def release(self) -> Decision:
        decision = self.cancel("agreed to release the slot for another day")
        day = self.time.get("other_day") or "another day"
        decision.tickets = [ticket("rebooking", f"{self.visit_id} wants {day}: book again.", blocks=False)]
        decision.say = ["released", "arrange_day"]
        return decision

    def keep_tomorrow(self) -> Decision:
        """Declined to release tomorrow. Only a problem if they also said they will be away."""
        if self.counts.get("away"):
            return self.hold("release_declined", "will be away tomorrow but did not release the slot.")
        self.time = {**self.time, "other_day": None}
        self.key, self.pending, self.agreed = "1", "details", True
        if self.complete or self.time.get("time_phrase"):
            decision = _schedule(self, "confirm")
        else:
            decision = self.make("ask_details", "keeps tomorrow; ask for details.", pending="details",
                                 say=["ask_details"])
        decision.forget_day = True
        decision.say = ["keep_tomorrow", *decision.say]
        return decision

    def with_window(self, window: str) -> Decision:
        """Continue with a window the customer has just settled."""
        self.time = {**self.time, "requested_window": window, "time_phrase": window}
        self.pending, self.agreed = "details", True
        decision = _schedule(self, "confirm")
        decision.agreed_window = window
        return decision


def _safety(t: _Turn, urgent: bool, opt_out: bool, gas: bool) -> Decision:
    code = "urgent_opt_out" if urgent and opt_out else "urgent" if urgent else "opt_out"
    keep = opt_out and not urgent and t.status == "confirmed"  # they still want the visit, just no more calls
    why = {"urgent": f"reported a danger: {t.words()}",
           "opt_out": "asked not to be called again; " + ("the visit stays confirmed" if keep else
                                                          "a person must decide about the visit"),
           "urgent_opt_out": f"reported a danger and asked not to be called again: {t.words()}"}[code]
    say = (["urgent_gas" if gas else "urgent"] if urgent else []) + (["opt_out"] if opt_out else [])
    priority = "urgent" if urgent else "normal"
    return t.make("opt_out" if keep else "hold", f"{why}.", reason_code=code, change="none" if keep else "hold",
                  say=say, do_not_call=opt_out, priority=priority, blocks_visit=not keep,
                  tickets=[ticket(code, f"{t.visit_id} {why}.", blocks=not keep, priority=priority)])


def _silence(t: _Turn) -> Decision:
    if t.pending == "cancel_check" and not t.counts.get("cancel_unclear"):
        return t.cancel("key 2 and no objection")
    if t.turn == 1 and t.status == "confirmed":
        return t.make("no_answer", "did not answer an extra call; the visit stays confirmed.")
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
        if t.complete and not t.time.get("time_phrase") and not t.time.get("other_day"):
            t.key, t.pending = t.value, "details"  # a promoted visit: its details are already on file
            return _schedule(t, "confirm" if t.value == "1" else "reschedule")
        return t.make("ask_details", f"pressed {t.value}; ask for details.", reason_code=f"key_{t.value}",
                      pending="details", say=["ask_details_move" if t.value == "3" else "ask_details"], key=t.value)
    if t.first_time("wrong_key"):
        return t.make("repeat_menu", f"pressed {t.value}; repeat the menu once.", reason_code="wrong_key",
                      pending="menu", say=["wrong_key", "menu"])
    return t.hold("wrong_key", "pressed a wrong key twice.")


def _answer_check(t: _Turn) -> Decision:
    """The answer to our own yes/no question is read from the words, not from the model."""
    said, change = t.value, t.check.get("change")
    wanted = t.wanted - {words.UNKNOWN}
    t.counts.pop("check", None)
    if words.UNKNOWN in t.wanted:  # "yes, at 9 at night" agrees to nothing we can do
        return t.hold("outside_hours", "asked for a time outside working hours.")
    if len(wanted) == 1:
        return t.with_window(wanted.pop())
    if change in ("cancel", "release"):
        if words.declines_release(said):  # "no", "don't cancel" or "haan visit rakho"
            return t.kept() if change == "cancel" else t.keep_tomorrow()
        if words.is_only_cancel(said) or words.is_only_yes(said):
            return t.release() if change == "release" else t.cancel("the customer said yes when asked")
    elif words.is_only_yes(said, keeping=True):
        return t.with_window(t.check["window"] if change == "time" else t.current)
    if (words.is_clear_yes(said) or words.names_cancel(said)) and t.first_time("check_unclear"):
        # "haan? kya bola?" or "cancel matlab kya": ask once more
        return t.ask_again()
    return t.hold("unclear_check", "did not give a clear yes to a direct question.")


def _cancel_check(t: _Turn, new_time: bool) -> Decision | None:
    """After key 2. Silence is handled in _silence. None means: go on to the scheduling rules."""
    said = t.value
    wants_time = new_time or t.reply.get("intent") == "reschedule"
    objects = (words.refuses_cancel(said) or words.is_mistake(said) or words.wants_to_keep(said)
               or (words.is_plain_no(said) and not words.names_cancel(said)))
    if objects and not wants_time:
        return t.kept()
    if not objects and not words.has_no(said) and not t.wanted and (
            words.is_only_yes(said) or words.is_only_cancel(said)):
        return t.cancel("pressed 2 and said yes")
    if wants_time:
        t.key, t.pending = "3", "details"
        return None
    if t.first_time("cancel_unclear"):
        return t.ask_again()
    return t.hold("cancel_unclear", "pressed 2 but did not clearly confirm the cancellation.")


def _release(t: _Turn) -> Decision:
    said, intent = t.value, t.reply.get("intent")
    if words.declines_release(said):
        return t.ask_check("release") if intent == "cancel" else t.keep_tomorrow()
    if (words.is_only_yes(said) or words.is_only_cancel(said)) and not words.has_no(said):
        return t.ask_check("release") if intent == "confirm" else t.release()
    if t.first_time("release_unclear"):
        return t.ask_again()
    return t.hold("release_unclear", "did not say whether to release the slot; another day is unresolved.")


def _text(t: _Turn) -> Decision:
    reply, said = t.reply, t.value
    intent = reply.get("intent", "unclear")
    new_details = t.new_details
    new_time = bool(reply.get("time_phrase") or reply.get("other_day") or t.wanted)
    question_only = intent == "question" and not new_details and not new_time
    if intent == "not_available" or words.says_away(said):
        t.counts["away"] = 1

    if intent == "needs_person" and t.status == "confirmed":
        why = f"wants a person to contact them; the visit stays confirmed. They said: {t.words()}"
        return t.make("needs_person", why, say=["person_will_contact"],
                      tickets=[ticket("needs_person", f"{t.visit_id} {why}", blocks=False)])
    if intent == "needs_person":
        return t.hold("needs_person", "needs a person.")
    if intent == "call_later":
        if t.status == "confirmed":
            return t.make("call_ended", "wants to talk later; the visit stays confirmed.", say=["goodbye"])
        if t.attempt == 1:
            return t.make("retry", "asked to be called later; call once more.", reason_code="call_later",
                          say=["call_later"])
        return t.hold("call_later", "could not talk on the second call either.")
    if question_only:
        return t.keep_asking()
    if t.pending == "check":
        return _answer_check(t)
    if t.pending == "release":
        return _release(t)
    if t.pending == "cancel_check":
        decision = _cancel_check(t, new_time)
        if decision:
            return decision
    if t.pending == "anything_else" and words.is_only_no(said):
        return t.make("call_ended", "had nothing more to say.", say=["goodbye"])

    # "Cancel it" cancels at once only as the answer to our own question, and only when the model
    # and the words both say so and nothing else. Otherwise one yes/no question comes first.
    if intent == "cancel" and words.is_only_cancel(said) and t.pending == "cancel_or_reschedule":
        return t.cancel("the customer said so")
    if intent == "cancel" or words.asks_to_cancel(said):
        return t.ask_check("cancel")

    if reply.get("other_day"):
        return t.make("ask_release", f"asked for {reply['other_day']}; ask about releasing tomorrow.",
                      reason_code="other_day", change=t.withdraw(), pending="release", say=["ask_release"])

    if intent == "not_available":
        if t.first_time("cancel_or_reschedule"):
            return t.make("cancel_or_reschedule", "will not be home; ask cancel or reschedule.",
                          reason_code="not_available", change=t.withdraw(), pending="cancel_or_reschedule",
                          say=["cancel_or_reschedule"])
        return t.hold("not_available", "will not be home and has not chosen.")

    if t.doubt:
        if t.doubt["window"]:
            return t.ask_check("time", t.doubt["window"])
        return t.ask_check("keep")

    if t.pending == "cancel_or_reschedule" and intent != "reschedule" and not new_time:
        return t.hold("cancel_or_reschedule_unclear", "did not choose between cancel and reschedule.")

    nothing_new = not new_details and not new_time
    if t.pending == "anything_else" and nothing_new and intent in ("confirm", "unclear", "give_details"):
        return t.make("call_ended", "had nothing more to say.", say=["goodbye"])
    if intent == "unclear" and nothing_new and t.pending not in ("time_choice", "landmark"):
        if t.first_time("unclear"):
            return t.ask_again()
        return t.hold("unclear", "stayed unclear after being asked again.")

    if t.pending == "menu":
        t.key = "3" if intent == "reschedule" else "1"
    return _schedule(t, intent)


def _schedule(t: _Turn, intent: str) -> Decision:
    """Rules 7 to 9, 13 and 14: which time, whether it is open, and whether details are complete."""
    if t.pending == "time_choice":
        # Only this reply counts: an earlier window must not be reused after an offer.
        window, vague = t.window, False
        if not window:
            # Unclear: one yes/no question before a hold. After a refusal, ask about the time they have.
            refused = words.is_plain_no(t.value) or t.refused
            if len(t.offered) == 1 and t.offered[0] != t.current and not refused:
                return t.ask_check("time", t.offered[0])
            return t.ask_check("keep")
    else:
        window = t.time.get("requested_window")
        vague = bool(t.time.get("time_phrase")) and not window
        if t.pending == "landmark" and not t.wanted and not words.has_no(t.value) and words.is_clear_yes(t.value):
            vague = False  # "that time is fine" agrees to the time we just named
    if t.time.get("other_day"):
        return t.hold("other_day", f"asked for {t.time['other_day']} and it is unresolved.")

    keep_or_move = [t.current, *[w for w in t.open if w != t.current]]

    if vague:
        if not t.first_time("time"):
            return t.hold("vague_time", f"gave no clear time (“{t.time['time_phrase']}”).")
        return t.make("offer_times", f"gave no time we can use (“{t.time['time_phrase']}”); offered real openings.",
                      reason_code="vague_time",
                      change=t.withdraw(), pending="time_choice", offered=keep_or_move,
                      say=["offer_keep_or_move" if len(keep_or_move) > 1 else "offer_keep_only"])

    if t.is_full(window):
        return t.say_full(window)

    wants_another = not window and (t.key == "3" or intent == "reschedule")
    unconfirm = t.withdraw() if wants_another or (window and window != t.current) else "none"
    if not (t.details.get("appliance") and t.details.get("problem")):
        question = t.detail_question()
        if not t.first_time(question):
            return t.hold("missing_details", "did not give the appliance and the problem.")
        return t.make("ask_missing", "details are incomplete; ask for the next one.", reason_code="missing_details",
                      change=unconfirm, pending="details", say=[question])
    if not t.details.get("landmark") and t.first_time("landmark"):
        return t.make("ask_landmark", "gave the problem; ask for a landmark.", reason_code="missing_landmark",
                      change=unconfirm, pending="landmark", say=[t.landmark_question(wants_another)])

    if wants_another:
        if not t.first_time("time"):
            return t.hold("vague_time", "did not say which time to move to.")
        return t.offer_openings()

    if window and window != t.current:
        t.counts = {}  # settled: a later request may be asked about again
        return t.make("move", f"moves to {window}.", change="move", window=window,
                      pending="anything_else", say=["moved", "anything_else"])
    if not t.agreed:
        return t.ask_check("keep")
    t.counts = {}
    known = ", ".join(t.details[k] for k in ("appliance", "problem", "landmark") if t.details.get(k))
    return t.make("confirm", f"confirmed at {t.current}: {known}.", reason_code="details_complete",
                  change="confirm", pending="anything_else", say=["confirmed", "anything_else"])


def _limit_turns(t: _Turn, decision: Decision) -> Decision:
    """After eight customer turns, keys included, an open question goes to a person."""
    if t.turn < MAX_TURNS or decision.pending is None:
        return decision
    if decision.pending == "anything_else":  # nothing is unresolved: just end the call
        decision.pending = None
        decision.say = [*[name for name in decision.say if name != "anything_else"], "goodbye"]
        return decision
    asked = [x for x in decision.tickets if not x["blocks_visit"]]
    decision = t.hold("turn_limit", f"is still unresolved after {MAX_TURNS} turns.")
    decision.tickets += asked
    return decision


def decide(state: dict, slots: list[dict]) -> Decision:
    t = _Turn(state, slots)
    flags, reply = state.get("flags") or {}, t.reply

    # (a) opt-out and urgent come first, from the rules or from the model. The model may not
    # turn an AC's cooling gas into an emergency.
    urgent = bool(flags.get("urgent") or (reply.get("urgent") and not flags.get("refrigerant")))
    opt_out = bool(flags.get("opt_out") or reply.get("opt_out") or reply.get("intent") == "opt_out")
    if urgent or opt_out:
        return _safety(t, urgent, opt_out, bool(flags.get("gas")))

    if t.kind == "no_answer":
        return _silence(t)
    if t.kind == "key":
        return _limit_turns(t, _keypress(t))

    if state.get("small_talk"):
        return _limit_turns(t, t.small_talk(state["small_talk"]))

    # (c) the booking change, then (b) the question is added in front of the reply
    decision = _text(t)
    question, faq = reply.get("question"), state.get("faq") or {}
    if question and reply.get("intent") != "needs_person":  # a person is taking over anyway
        if faq.get("answer"):
            note = f"asked {t.words()}; answered from the FAQ ({(faq.get('evidence') or {}).get('choice')})"
            decision.say = ["faq_answer", *decision.say]
        else:
            code = "faq_failed" if faq.get("failed") else "faq_unknown"
            why = "the FAQ search failed" if faq.get("failed") else "the FAQ has no answer"
            note = f"asked {t.words()}; {why}, so a person will follow up"
            decision.tickets = [*decision.tickets, ticket(code, f"{t.visit_id} asked {t.words()}; {why}.", blocks=False)]
            decision.say = ["question_unknown", *decision.say]
        if decision.action == "answer_and_resume":
            decision.reason = f"{t.visit_id} {note}. The visit stays {t.status}."
        else:
            decision.reason += f" Also {note}."
    return _limit_turns(t, decision)
