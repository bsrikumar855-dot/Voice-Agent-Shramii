"""The natural conversation: a greeting, spoken times, and one question at a time."""

import re

import pytest
from test_cases import Call, rows, said, tickets, where

from shramii import replies, runner

FRIDGE = dict(appliance="fridge", problem="not cooling")
CLOCK = re.compile(r"\b\d\d:00\b")


@pytest.mark.parametrize("language,name,time", [
    ("en", "automated assistant from Shramii call desk", "9 to 11 AM"),
    ("hinglish", "Shramii call desk ka automated assistant", "subah 9 se 11 baje"),
    ("hi", "ऑटोमेटेड असिस्टेंट", "सुबह 9 से 11 बजे")])
def test_the_greeting_says_who_when_and_then_the_brief_s_sentence(language, name, time):
    opening = replies.opening("09:00", language)
    assert name in opening and time in opening
    assert opening.endswith("Press 1 to confirm tomorrow’s visit, 2 to cancel, 3 to reschedule.")


def test_a_real_call_opens_with_the_greeting(demo_day):
    call = runner.start_call("V01")
    assert "Shramii call desk" in call["agent_says"] and call["agent_says"].endswith(replies.MENU)


@pytest.mark.parametrize("language", ["en", "hinglish", "hi"])
def test_no_sentence_says_a_time_like_a_clock(language):
    outcome = {"window_now": "14:00", "window_asked": "09:00", "offered": ["14:00", "16:00"], "check": {"window": "16:00"}}
    for name in replies.TEXT:
        spoken = replies.say({**outcome, "say": [name]}, language)
        assert spoken and not CLOCK.search(spoken) and "{" not in spoken, name


def test_the_customer_hears_words_and_the_records_keep_the_clock(demo_day):
    call = Call("V07", said("reschedule", **FRIDGE, landmark="school", time_phrase="4 PM", requested_window="16:00", language="en"))
    call.send("3")
    call.send("Fridge is not cooling, near the school, 4 PM")
    assert "4 to 6 PM" in call.last["agent_reply"] and not CLOCK.search(call.last["agent_reply"])
    assert where("V07") == ("confirmed", "Bala", "16:00") and "14:00 to 16:00" in call.last["outcome"]["reason"]


def at_the_landmark(*more):
    """V01 pressed 1 and gave the problem: now "Is there a landmark? And is 9 to 11 AM still okay?"."""
    call = Call("V01", said("give_details", **FRIDGE, language="en"), *more)
    call.send("1")
    call.send("My fridge is not cooling")
    assert call.last["outcome"]["pending"] == "landmark" and where("V01")[0] == "booked"
    assert "landmark" in call.last["agent_reply"] and "9 to 11 AM" in call.last["agent_reply"]
    return call


@pytest.mark.parametrize("misread", ["unclear", "confirm", "give_details"])
@pytest.mark.parametrize("text", ["kya bola?", "hello?", "nahi"])
def test_these_replies_do_not_confirm(demo_day, text, misread):
    call = at_the_landmark(said(misread))
    call.send(text)
    assert where("V01") == ("booked", "Asha", "09:00") and tickets("V01") == [] and call.last["call_open"]


def test_a_plain_yes_confirms_without_a_landmark(demo_day):
    at_the_landmark(said("confirm")).send("haan")
    assert where("V01") == ("confirmed", "Asha", "09:00") and tickets("V01") == []


@pytest.mark.parametrize("phrase", ["woh time", None])
def test_a_landmark_and_that_time_is_fine_confirms_at_once(demo_day, phrase):
    at_the_landmark(said("give_details", landmark="near the temple", time_phrase=phrase)).send(
        "Mandir ke paas, woh time theek hai")
    assert where("V01") == ("confirmed", "Asha", "09:00") and tickets("V01") == []
    assert rows("SELECT landmark FROM visits WHERE visit_id = 'V01'")[0]["landmark"] == "near the temple"


@pytest.mark.parametrize("window", [None, "16:00", "09:00"])
def test_a_landmark_and_another_time_does_not_confirm(demo_day, window):
    at_the_landmark(said("give_details", landmark="near the temple", time_phrase="shaam ko", requested_window=window)).send(
        "Mandir ke paas, shaam ko aana")
    assert where("V01") == ("booked", "Asha", "09:00") and tickets("V01") == []


def test_key_3_asks_one_thing_at_a_time(demo_day):
    call = Call("V07", said("give_details", appliance="geyser", language="en"), said("give_details", problem="not heating", language="en"),
                said("give_details", landmark="opposite the school", language="en"),
                said("reschedule", time_phrase="4 PM", requested_window="16:00", language="en"))
    asked = [call.send(text)["outcome"]["say"] for text in ("3", "It is the geyser", "It does not heat", "Opposite the school")]
    assert asked == [["ask_details_move"], ["ask_problem"], ["ask_landmark"], ["offer_time"]]
    call.send("4 PM please")
    assert where("V07") == ("confirmed", "Bala", "16:00") and where("W03")[1:] == ("Asha", "14:00")


def test_everything_in_one_sentence_is_not_asked_again(demo_day):
    call = Call("V01", said("give_details", **FRIDGE, landmark="near the temple", time_phrase="9 baje", requested_window="09:00"))
    call.send("1")
    call.send("Fridge thanda nahi ho raha, mandir ke paas, subah 9 baje")
    assert where("V01") == ("confirmed", "Asha", "09:00")


# A full time, asked for after "Which time would you like?"
def asked_for_nine(window, *more):
    call = Call("V07", said("give_details", appliance="geyser", problem="not heating", language="en"),
                said("give_details", landmark="opposite the school", language="en"),
                said("reschedule", time_phrase="9 AM", requested_window=window, language="en"), *more)
    for text in ("3", "Geyser is not heating", "Opposite the school", "9 AM please"):
        call.send(text)
    return call


@pytest.mark.parametrize("window", ["09:00", None])
def test_a_full_time_is_called_full_and_the_open_one_is_offered(demo_day, window):
    call = asked_for_nine(window, said("confirm", time_phrase="Yes", requested_window="16:00", language="en"))
    assert "9 to 11 AM is already full" in call.last["agent_reply"] and "4 to 6 PM" in call.last["agent_reply"]
    assert call.last["outcome"]["offered"] == ["16:00"] and where("V07") == ("booked", "Asha", "14:00")
    call.send("Yes")
    assert where("V07") == ("confirmed", "Bala", "16:00") and tickets("V07") == []
    assert where("W03")[1:] == ("Asha", "14:00")


@pytest.mark.parametrize("window", ["09:00", None])
def test_a_full_time_asked_for_twice_goes_to_a_person(demo_day, window):
    call = asked_for_nine(window, said("reschedule", time_phrase="9 AM", requested_window=window, language="en"))
    assert where("V07")[0] == "booked"
    call.send("No, I want 9 AM")
    assert where("V07") == ("held", "Asha", "14:00") and [t["reason_code"] for t in tickets("V07")] == ["window_full"]


@pytest.mark.parametrize("window", ["09:00", None])
def test_a_full_time_after_a_vague_one_is_called_full(demo_day, window):
    call = Call("V08", said("give_details", appliance="AC", problem="water leaking", landmark="bus stand", time_phrase="after lunch"),
                said("reschedule", time_phrase="subah 9 baje", requested_window=window))
    call.send("1")
    call.send("AC se paani tapak raha hai, bus stand ke paas, after lunch")
    assert call.last["outcome"]["offered"] == ["14:00", "16:00"]
    call.send("subah 9 baje aa jao")
    assert "subah 9 se 11 baje bhar chuka hai" in call.last["agent_reply"]
    assert "shaam 4 se 6 baje" in call.last["agent_reply"] and call.last["outcome"]["offered"] == ["16:00"]
    assert where("V08") == ("booked", "Bala", "14:00") and tickets("V08") == []


def test_a_full_time_only_the_ai_said_leaves_a_confirmed_visit_alone(demo_day):
    call = Call("V01", said("give_details", **FRIDGE, landmark="near the temple", time_phrase="9 baje", requested_window="09:00"),
                said("reschedule", time_phrase="woh wala", requested_window="11:00"))
    call.send("1")
    call.send("Fridge thanda nahi ho raha, mandir ke paas, subah 9 baje")
    assert where("V01")[0] == "confirmed"
    call.send("Woh wala time kar do")
    assert where("V01") == ("confirmed", "Asha", "09:00") and tickets("V01") == []
    assert "subah 9 se 11 baje ki visit rakhoon" in call.last["agent_reply"]
    assert "11 se 1 baje" not in call.last["agent_reply"]


@pytest.mark.parametrize("language,first", [("hinglish", "Shaam 4 se 6 baje"), ("en", "9 to 11 AM is full")])
def test_every_sentence_starts_with_a_capital_letter(language, first):
    outcome = {"window_now": "16:00", "window_asked": "09:00", "offered": ["16:00"], "check": {"window": "16:00"}}
    assert first in replies.say({**outcome, "say": ["window_full_none"]}, language)
    for name in replies.TEXT:
        assert not re.search(r"(^|[.!?] )[a-z]", replies.say({**outcome, "say": [name]}, language)), name
