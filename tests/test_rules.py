"""Every row of SPEC.md section 4, plus extraction retries. No database, network or key."""

import pytest
from conftest import ScriptedModel, reply
from pydantic import ValidationError

from shramii import guardrails, replies
from shramii.decision import decide, merge_reply
from shramii.extraction import ExtractionFailed, extract

SLOTS = [
    {"technician": "Asha", "window_start": "09:00", "visit_id": "V01"},
    {"technician": "Bala", "window_start": "11:00", "visit_id": "V05"},
    {"technician": "Bala", "window_start": "16:00", "visit_id": None},
]
DETAILS = {"appliance": "fridge", "problem": "not cooling", "landmark": "near the temple"}
NO_TIME = dict(time_phrase=None, requested_window=None)


def turn(kind="text", value="haan", model=None, **state):
    base = {"visit_id": "V01", "event": {"kind": kind, "value": value}, "key": "1", "pending": "details",
            "status": "booked", "turn": 2, "attempt": 1, "counts": {}, "details": dict(DETAILS),
            "time": {}, "flags": {}, "address_on_file": True, "offered": []}
    if model is not None:
        base["reply"] = model.model_dump()
        base["details"], base["time"] = merge_reply(state.get("details", base["details"]), state.get("time", {}),
                                                    base["reply"], value, state.get("offered", []), "09:00")
        state.pop("details", None), state.pop("time", None)
    return {**base, **state}


def run(**kwargs):
    return decide(turn(**kwargs), SLOTS)


def codes(decision):
    return [t["reason_code"] for t in decision.tickets]


def test_rule_1_opt_out():
    decision = run(flags={"opt_out": True})
    assert (decision.change, decision.do_not_call, codes(decision), decision.pending) == \
        ("hold", True, ["opt_out"], None)


def test_rule_2_hazard_and_the_gas_prompt():
    decision = run(flags={"urgent": True})
    assert (decision.change, codes(decision), decision.priority, decision.say) == \
        ("hold", ["urgent"], "urgent", ["urgent"])
    gas = run(flags={"urgent": True, "gas": True})
    spoken = replies.say({"say": gas.say}, "en")
    assert "1906" in spoken and "switch" not in spoken.lower() and "plug" not in spoken.lower()


def test_urgent_and_opt_out_together_make_one_ticket_and_no_promise():
    decision = run(flags={"urgent": True, "opt_out": True})
    assert codes(decision) == ["urgent_opt_out"] and decision.do_not_call and decision.priority == "urgent"
    spoken = replies.say({"say": decision.say + ["question_unknown", "hold"], "opted_out": True}, "en")
    assert "follow up" not in spoken and "will check" not in spoken and "will not call" in spoken


def test_model_flags_are_a_second_layer():
    assert codes(run(model=reply(urgent=True))) == ["urgent"]
    assert codes(run(model=reply(intent="opt_out"))) == ["opt_out"]


def test_rule_3_no_answer():
    first = run(kind="no_answer", value="", pending="menu", turn=1, key=None)
    assert (first.action, first.change, first.tickets) == ("retry", "none", [])
    second = run(kind="no_answer", value="", pending="menu", turn=1, key=None, attempt=2)
    assert (second.change, codes(second)) == ("hold", ["no_answer"])


def test_rule_4_wrong_key():
    first = run(kind="key", value="7", pending="menu", key=None)
    assert (first.action, first.change, first.tickets) == ("repeat_menu", "none", [])
    assert replies.MENU in replies.say({"say": first.say}, "hi")
    second = run(kind="key", value="7", pending="menu", key=None, counts=first.counts)
    assert (second.change, codes(second)) == ("hold", ["wrong_key"])


def test_rule_5_will_not_be_home():
    first = run(model=reply(intent="not_available", **NO_TIME), status="confirmed")
    assert (first.change, first.pending, first.tickets) == ("withdraw", "cancel_or_reschedule", [])
    second = run(model=reply(intent="unclear", **NO_TIME), pending=first.pending, counts=first.counts)
    assert (second.change, codes(second)) == ("hold", ["cancel_or_reschedule_unclear"])


def test_rule_6_cancel_is_immediate_only_as_the_answer_to_our_question():
    cancel = dict(value="Cancel it", model=reply(intent="cancel", **NO_TIME))
    assert run(**cancel, pending="cancel_or_reschedule").change == "cancel"
    asked = run(**cancel, pending="details")
    assert (asked.change, asked.check["change"]) == ("none", "cancel")


def test_key_2_asks_first():
    asked = run(kind="key", value="2", pending="menu", key=None)
    assert (asked.change, asked.pending) == ("none", "cancel_check")
    assert run(kind="no_answer", value="", pending="cancel_check").change == "cancel"
    unclear = run(value="hmm", model=reply(intent="unclear", **NO_TIME), pending="cancel_check", key="2")
    assert (unclear.change, unclear.pending) == ("none", "cancel_check")
    assert run(kind="no_answer", value="", pending="cancel_check", counts=unclear.counts).change == "hold"
    objection = run(value="nahi", model=reply(intent="confirm", **NO_TIME), pending="cancel_check", key="2", details={})
    assert (objection.change, objection.action) == ("none", "kept")


def test_rule_7_vague_time():
    first = run(value="after lunch", model=reply(time_phrase="after lunch", requested_window=None))
    assert (first.change, first.pending, first.offered) == ("none", "time_choice", ["09:00", "16:00"])
    second = run(value="maybe", model=reply(intent="unclear", time_phrase="maybe", requested_window=None),
                 pending="time_choice", offered=first.offered, counts=first.counts)
    assert (second.change, second.check["change"]) == ("none", "keep")
    third = run(value="dekhte hain", model=reply(intent="unclear", **NO_TIME), pending="check", check=second.check,
                counts=second.counts)
    assert codes(third) == ["unclear_check"]


def test_no_open_window_still_makes_a_whole_sentence():
    full = [{"technician": "Asha", "window_start": "09:00", "visit_id": "V01"}]
    decision = decide(turn(value="after lunch", model=reply(time_phrase="after lunch", requested_window=None)), full)
    spoken = replies.say({"say": decision.say, "offered": decision.offered, "window_now": "09:00"}, "en")
    assert decision.offered == ["09:00"] and "move you to ." not in spoken and "keep 9 to 11 AM" in spoken  # no-shortcuts: allow the user's approved patch says times aloud, not 09:00


def test_rule_8_window_full():
    first = run(value="11 baje", model=reply(time_phrase="11 baje", requested_window="11:00"), key="3")
    assert (first.change, first.pending, first.offered) == ("none", "time_choice", ["16:00"])
    accepted = run(value="haan", model=reply(intent="confirm", **NO_TIME), pending="time_choice", offered=["16:00"],
                   key="3", counts=first.counts)
    assert (accepted.change, accepted.window) == ("move", "16:00")


def test_two_offers_and_an_unclear_answer_never_reuse_an_old_window():
    decision = run(model=reply(intent="confirm", **NO_TIME), pending="time_choice",
                   offered=["09:00", "16:00"], counts={"time": 1},
                   time={"time_phrase": "9 baje", "requested_window": "09:00"})
    assert (decision.change, decision.pending) == ("none", "check")


@pytest.mark.parametrize("words", ["Haan, woh theek hai", "ok fine", "ठीक है", "pehle wala", "keep it", "subah wala"])
def test_a_window_the_words_do_not_name_is_asked_about(words):
    """Seen live: two windows offered, "woh theek hai", and the model chose one."""
    decision = run(value=words, model=reply(intent="confirm", time_phrase=words, requested_window="09:00"),
                   pending="time_choice", offered=["09:00", "16:00"], counts={"time": 1})
    assert (decision.change, decision.pending, decision.check["window"]) == ("none", "check", "09:00")


@pytest.mark.parametrize("words", ["9 baje theek hai", "९ बजे", "nine is fine"])
def test_a_named_choice_is_accepted(words):
    decision = run(value=words, model=reply(intent="confirm", time_phrase=words, requested_window="09:00"),
                   pending="time_choice", offered=["09:00", "16:00"], counts={"time": 1})
    assert decision.change == "confirm"


def test_rule_9_same_day_window():
    assert run(value="9 baje", model=reply(requested_window="09:00")).change == "confirm"
    moved = run(value="4 baje", model=reply(time_phrase="4 baje", requested_window="16:00"))
    assert (moved.change, moved.window) == ("move", "16:00")


def test_rule_10_another_day():
    asked = run(model=reply(intent="not_available", other_day="Friday", **NO_TIME), status="confirmed")
    assert (asked.change, asked.pending) == ("withdraw", "release")
    released = run(model=reply(intent="cancel", **NO_TIME), pending="release", time={"other_day": "Friday"})
    assert (released.change, codes(released)) == ("cancel", ["rebooking"])
    assert not released.tickets[0]["blocks_visit"]
    declined = dict(value="no, keep tomorrow", model=reply(intent="confirm", **NO_TIME), pending="release")
    kept = run(**declined, time={"other_day": "Friday"})
    assert (kept.change, kept.forget_day, kept.tickets) == ("confirm", True, [])
    away = run(**declined, time={"other_day": "Friday"}, counts={"away": 1})
    assert (away.change, codes(away)) == ("hold", ["release_declined"])


@pytest.mark.parametrize("pending,known,question", [
    ("details", {}, "ask_details"), ("details", {"appliance": "fridge"}, "ask_problem"),
    ("landmark", {"appliance": "fridge", "problem": "not cooling"}, "ask_landmark_and_time")])
def test_rule_11_answer_from_the_faq_returns_to_the_question(pending, known, question):
    model = reply(intent="question", question="visit fee?", appliance=None, problem=None, landmark=None,
                  **NO_TIME)
    decision = decide({**turn(model=model, pending=pending, details=known), "faq": {"answer": "Rs 299."}}, SLOTS)
    assert (decision.change, decision.tickets, decision.pending) == ("none", [], pending)
    assert decision.say == ["faq_answer", question]


@pytest.mark.parametrize("faq,code", [({"answer": None}, "faq_unknown"), ({"failed": True}, "faq_failed")])
def test_rule_12_unknown_question_opens_a_non_blocking_ticket(faq, code):
    model = reply(intent="question", question="total cost?", appliance=None, problem=None, landmark=None,
                  **NO_TIME)
    decision = decide({**turn(model=model, pending="anything_else", status="confirmed"), "faq": faq}, SLOTS)
    assert (decision.change, codes(decision), decision.tickets[0]["blocks_visit"]) == ("none", [code], False)


@pytest.mark.parametrize("changes", [{}, dict(NO_TIME)])
def test_rule_13_complete_confirmation(changes):
    decision = run(model=reply(**changes), details={})
    assert (decision.change, decision.pending) == ("confirm", "anything_else")


def test_rule_13_a_landmark_is_asked_for_once_and_is_optional():
    first = run(model=reply(landmark=None), details={})
    assert (first.change, first.pending, first.say, first.tickets) == ("none", "landmark", ["ask_landmark"], [])
    second = run(model=reply(intent="confirm", appliance=None, problem=None, landmark=None, **NO_TIME), pending="landmark",
                 details={"appliance": "fridge", "problem": "not cooling"}, counts=first.counts)
    assert (second.change, second.pending) == ("confirm", "anything_else")


def test_rule_14_missing_details_are_asked_once():
    first = run(model=reply(problem=None), details={})
    assert (first.change, first.say) == ("none", ["ask_problem"])  # no-shortcuts: allow the user asked to update rule 14 to one question at a time
    second = run(model=reply(problem=None), details={}, counts=first.counts)
    assert codes(second) == ["missing_details"]


def test_rule_15_unrecognised_intent_is_asked_once():
    model = reply(intent="unclear", appliance=None, problem=None, landmark=None, **NO_TIME)
    first = run(model=model, details={})
    assert (first.action, first.tickets) == ("ask_again", [])
    second = run(model=model, details={}, counts=first.counts)
    assert codes(second) == ["unclear"]


def test_eight_turns_go_to_a_person():
    assert codes(run(model=reply(problem=None), details={}, turn=8)) == ["turn_limit"]


@pytest.mark.parametrize("text,flag", [
    ("There is a burning smell", "urgent"),
    ("प्लग से धुआं निकल रहा है", "urgent"),
    ("Gas leak ho rahi hai", "gas"),
    ("Mujhe call mat karo", "opt_out"),
])
def test_guardrails_match(text, flag):
    assert guardrails.check(text)[flag]


@pytest.mark.parametrize("text", [
    "Jaldi aana", "जल्दी भेजिए", "AC gas refill chahiye", "Cancel mat karna",
    "Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11.",
])
def test_guardrail_near_misses(text):
    assert not any(guardrails.check(text).values())


def test_a_question_with_no_question_in_it_is_unclear():
    """Seen live for "say that again": rejecting it twice put the visit on hold."""
    assert reply(intent="question", question=None).intent == "unclear"
    with pytest.raises(ValidationError):
        reply(intent="something else")


def test_model_is_tried_twice_in_total():
    recovering = ScriptedModel(TimeoutError(), reply())
    assert extract(recovering, "hello").appliance == "fridge"
    assert recovering.calls == 2

    failing = ScriptedModel(TimeoutError(), "not a reply", reply())
    with pytest.raises(ExtractionFailed):
        extract(failing, "hello")
    assert failing.calls == 2
