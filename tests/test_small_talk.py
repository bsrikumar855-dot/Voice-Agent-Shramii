"""Asking for another language, and saying hello. Both only repeat the open question."""

import pytest
from test_app import app, call, say, spoken
from test_cases import Call, rows, said, tickets, where

from shramii import replies, words

FRIDGE = dict(appliance="fridge", problem="not cooling")


def heard(call):
    return call.last["agent_reply"]


def test_the_user_s_own_call(app):
    """V01 on 28 Dec 2026: "Speak in tamil" was ignored, and one "Hello" put the visit on hold."""
    page = say(say(call(app(said("give_details", language="en")), "V01"), "Speak in tamil"), "Hello")
    assert where("V01") == ("booked", "Asha", "09:00") and tickets("V01") == []
    assert spoken(page)[2].startswith("வணக்கம்!") and spoken(page)[2].endswith(replies.MENU)
    assert spoken(page)[-1] == replies.MENU
    assert "greeting or a request" in "".join(block.proto.body for block in page.get("html"))


@pytest.mark.parametrize("text,language", [
    ("Speak in tamil", "ta"), ("Tamil please", "ta"), ("Can you speak Tamil?", "ta"), ("தமிழ்ல பேசுங்க.", "ta"),
    ("Hindi mein baat karo", "hi"), ("हिंदी में बात कीजिए।", "hi"), ("Hindi", "hi"), ("இந்தியில பேசுங்க", "hi"),
    ("I want to talk in English", "en"), ("अंग्रेज़ी में बोलिए", "en"), ("English mein boliye", "en")])
def test_a_request_for_a_language(text, language):
    assert words.asks_for_language(text) == language


@pytest.mark.parametrize("text", [
    "The technician should speak Tamil", "I don't speak Hindi", "Tamil nahi aata", "English or Hindi", "My Tamil neighbour is home",
    "Speak louder", "Cancel it in Hindi", "Fridge is not cooling, speak in Tamil", "talk to me", "", "हाँ"])
def test_a_sentence_that_only_mentions_a_language_changes_nothing(text):
    assert words.asks_for_language(text) is None


@pytest.mark.parametrize("text,hello", [
    ("Hello", True), ("hello ji", True), ("Hi there!", True), ("Namaste", True), ("नमस्ते जी", True), ("हैलो?", True), ("வணக்கம்", True),
    ("ஹலோ", True), ("Good evening", True), ("ji", False), ("haan ji", False), ("Hello, fridge is not cooling", False),
    ("hello cancel it", False), ("yes hello", False), ("", False), ("evening", False)])
def test_what_counts_as_hello(text, hello):
    assert words.is_hello(text) is hello


HINGLISH = "Kaunsi machine mein dikkat hai"


@pytest.mark.parametrize("asked,question,after_hello", [
    ("Speak in Tamil", "எந்த மெஷின்ல பிரச்சனை", "எந்த மெஷின்ல பிரச்சனை"), ("Hindi mein baat karo", HINGLISH, HINGLISH),
    ("हिंदी में बोलिए", "कौन सी मशीन में दिक्कत है", HINGLISH)])  # English letters are never answered in Devanagari
def test_the_open_question_is_repeated_in_the_new_language(demo_day, asked, question, after_hello):
    call = Call("V02")
    call.send("1")
    call.send(asked)
    assert question in heard(call) and call.last["outcome"]["pending"] == "details" and call.model.calls == 0
    call.send("Hello")  # typed in English letters, but the language that was asked for stays
    assert after_hello in heard(call) and where("V02")[0] == "booked" and tickets("V02") == []


def test_the_language_stays_until_the_customer_changes_it(demo_day):
    call = Call("V02", said("give_details", **FRIDGE, language="en"), said("give_details", landmark="temple", language="ta"),
                said("unclear", language="hi"))
    for text in ("1", "Speak in Tamil", "Fridge is not cooling"):
        call.send(text)
    assert "அடையாளம்" in heard(call)  # a sentence typed in English does not change it back
    call.send("Speak in English")
    assert heard(call).startswith("Sure, we can speak in English.") and "landmark" in heard(call)
    call.send("கோயில் பக்கத்துல, அந்த நேரம் சரி.")
    assert "உறுதி" in heard(call) and where("V02")[0] == "confirmed"  # another script does


def test_a_second_hello_is_handled_as_before(demo_day):
    call = Call("V02", said("give_details"), said("give_details"))
    call.send("1")
    call.send("Hello")
    assert heard(call) == replies.TEXT["ask_details"]["en"] and call.model.calls == 0
    call.send("Hello")
    assert where("V02")[0] == "booked" and call.model.calls == 1
    call.send("Hello")
    assert where("V02")[0] == "held" and len(tickets("V02")) == 1


@pytest.mark.parametrize("text", ["Hello", "Speak in Hindi"])
def test_small_talk_never_answers_the_cancel_question(demo_day, text):
    call = Call("V04", said("cancel", language="en"), said("confirm"))
    call.send("I want to cancel my visit")
    call.send(text)
    assert where("V04") == ("booked", "Asha", "11:00") and call.last["outcome"]["pending"] == "check"
    call.send("haan")
    assert where("V04")[0] == "cancelled"


@pytest.mark.parametrize("text", ["Hello", "Speak in Tamil"])
def test_small_talk_after_a_confirmation_keeps_it(demo_day, text):
    call = Call("V01", said("give_details", **FRIDGE, landmark="temple", time_phrase="9", requested_window="09:00", language="en"))
    call.send("1")
    call.send("Fridge is not cooling, near the temple, 9 AM")
    call.send(text)
    assert where("V01")[0] == "confirmed" and call.last["call_open"] and tickets("V01") == []


def test_asking_for_a_language_again_and_again_reaches_a_person(demo_day):
    call = Call("V02")
    call.send("1")
    for number in range(7):
        call.send("Speak in Tamil" if number % 2 else "Speak in Hindi")
    assert where("V02")[0] == "held" and tickets("V02")[0]["reason_code"] == "turn_limit"


def test_the_reason_is_useful_to_a_person(demo_day):
    call = Call("V02")
    call.send("1")
    call.send("Speak in Tamil")
    assert call.last["outcome"]["reason"] == "V02 asked to speak Tamil; the open question is repeated."
    assert rows("SELECT count(*) AS n FROM call_responses")[0]["n"] == 2


def chosen(app, visit_id, language, *replies):
    page = app(*replies)
    page.selectbox(key="language").select(language).run()
    return say(call(page, visit_id), "1")


def test_a_language_chosen_before_the_call_stays_when_the_customer_types_english(app):
    """The user's V05 call: it began in Tamil, and "Fridge problem , not proper cooling" turned it to English."""
    page = chosen(app, "V05", "ta", said("give_details", **FRIDGE, language="en"),
                  said("reschedule", landmark="temple", time_phrase="4 PM", requested_window="16:00", language="en"))
    page = say(page, "Fridge problem , not proper cooling")
    assert "அடையாளம்" in spoken(page)[-1]
    page = say(page, "Near the temple, but can we change that to 4 PM?")
    assert "மாத்தியாச்சு" in spoken(page)[-1] and where("V05") == ("confirmed", "Bala", "16:00")
    page = say(page, "Speak in English")
    assert spoken(page)[-1] == "Sure, we can speak in English. Anything else?"


def test_a_chosen_hindi_stays_too(app):
    page = say(chosen(app, "V02", "hi", said("give_details", **FRIDGE, language="en")), "My fridge is not cooling")
    assert spoken(page)[-1].startswith("Samajh gaya. Ghar ke paas")


@pytest.mark.parametrize("language", ["en", "saved"])
def test_english_and_as_saved_still_follow_the_customer(app, language):
    page = say(chosen(app, "V02", language, said("give_details", **FRIDGE, language="hinglish")), "Fridge thanda nahi ho raha")
    assert spoken(page)[-1].startswith("Samajh gaya. Ghar ke paas")
