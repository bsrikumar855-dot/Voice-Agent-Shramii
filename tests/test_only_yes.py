"""Audit, 28 Dec 2026. A yes word inside another sentence is not a yes: "haan? kya bola?" cancelled a visit.

The scripted AI reads every reply as agreement, because the code must catch it.
"""

import pytest
from test_cases import Call, said, tickets, where
from test_word_checks import offered_v07

from shramii import words

NOT_YES = ["hello ji", "haan bolo", "haan? kya bola?", "haan ek minute", "haan kaun bol raha hai",
           "yes who is this?", "ok wait"]
YES_CANCEL = ["Haan", "haan ji", "ji haan", "yes please", "haan kar do", "haan cancel kar do", "theek hai",
              "haan bilkul", "ok", "हाँ", "haan bhai", "yes cancel it"]
YES_RELEASE = ["Haan", "haan chhod do", "haan ji", "yes please", "theek hai"]


def cancel_question(*more):
    call = Call("V04", said("cancel"), *more)
    call.send("Fridge pehle hi theek ho gaya, aane ki zaroorat nahi")
    assert call.last["outcome"]["reason_code"] == "check_cancel"
    return call


def key_2(*more):
    call = Call("V04", *more)
    call.send("2", kind="key")
    assert call.last["outcome"]["action"] == "check_cancel"
    return call


def release_question(*more):
    call = Call("V04", said("reschedule", other_day="parso"), *more)
    call.send("Kal mat aana, parso aana")
    assert "chhod" in call.last["agent_reply"] or "release" in call.last["agent_reply"]
    return call


QUESTIONS = {"cancel": cancel_question, "key 2": key_2, "release": release_question}


@pytest.mark.parametrize("text", NOT_YES)
@pytest.mark.parametrize("question", QUESTIONS)
def test_a_yes_word_in_another_sentence_changes_nothing(demo_day, question, text):
    call = QUESTIONS[question](said("cancel"))
    call.send(text, kind="text")
    assert where("V04") == ("booked", "Asha", "11:00") and tickets("V04") == []
    assert call.last["call_open"]


@pytest.mark.parametrize("question,text", [(q, t) for q in ("cancel", "key 2") for t in YES_CANCEL]
                         + [("release", t) for t in YES_RELEASE])
def test_a_real_yes_still_works(demo_day, question, text):
    call = QUESTIONS[question](said("cancel"))
    call.send(text, kind="text")
    assert where("V04")[0] == "cancelled"


@pytest.mark.parametrize("question", QUESTIONS)
@pytest.mark.parametrize("then,status", [("Haan", "cancelled"), ("haan? kya bola?", "held")])
def test_the_question_is_repeated_once(demo_day, question, then, status):
    call = QUESTIONS[question](said("cancel"), said("cancel"))
    call.send("haan? kya bola?", kind="text")
    assert call.last["outcome"]["action"] == "ask_again"
    call.send(then, kind="text")
    assert where("V04")[0] == status and len(tickets("V04")) == (0 if question != "release" and status == "cancelled" else 1)


def test_an_answer_with_no_yes_word_still_holds_at_once(demo_day):
    call = cancel_question(said("unclear"))
    call.send("hmm", kind="text")
    assert where("V04")[0] == "held"


@pytest.mark.parametrize("text", YES_CANCEL + YES_RELEASE + ["haan, छोड़ दो", "ठीक है जी"])
def test_only_yes_accepts(text):
    assert words.is_only_yes(text) or words.asks_to_cancel(text)


@pytest.mark.parametrize("text", NOT_YES + ["nahi", "haan?", "", "please", "haan 4 baje"])
def test_only_yes_rejects(text):
    assert not words.is_only_yes(text)


# The same bug with the word "cancel": asking what it means cancelled the visit
NOT_A_REQUEST = ["haan cancel kya hota hai", "cancel matlab kya", "what does cancel mean", "cancel ke baare mein batao",
                 "cancel karne ka charge kitna hai", "haan cancel ek minute", "कैंसल का मतलब क्या है"]
REQUEST = ["Cancel it", "cancel", "cancel kar do", "haan cancel kar dijiye", "visit cancel karna hai",
           "main cancel karna chahta hoon", "yes I want to cancel", "please cancel my visit", "कैंसल कर दो"]


def cancel_or_reschedule(*more):
    call = Call("V04", said("not_available"), *more)
    call.send("Actually, I will not be home")
    assert call.last["outcome"]["action"] == "cancel_or_reschedule"
    return call


ALL_QUESTIONS = {**QUESTIONS, "cancel or reschedule": cancel_or_reschedule}


@pytest.mark.parametrize("text", NOT_A_REQUEST)
@pytest.mark.parametrize("question", ALL_QUESTIONS)
def test_a_question_about_cancelling_is_asked_again(demo_day, question, text):
    call = ALL_QUESTIONS[question](said("cancel"), said("cancel"))
    call.send(text, kind="text")
    assert where("V04") == ("booked", "Asha", "11:00") and tickets("V04") == []
    assert call.last["call_open"]
    call.send("haan", kind="text")
    assert where("V04")[0] == "cancelled"


@pytest.mark.parametrize("text", REQUEST)
@pytest.mark.parametrize("question", ALL_QUESTIONS)
def test_a_real_request_still_cancels_at_once(demo_day, question, text):
    call = ALL_QUESTIONS[question](said("cancel"))
    call.send(text, kind="text")
    assert where("V04")[0] == "cancelled"


def test_a_request_with_more_in_it_is_asked_once(demo_day):
    call = cancel_or_reschedule(said("cancel"), said("cancel"))
    call.send("cancel it, I am travelling")
    assert where("V04")[0] == "booked" and call.last["outcome"]["action"] == "check"
    call.send("yes")
    assert where("V04")[0] == "cancelled"


# The word set for a yes also held "keep it" and "confirm", so "haan visit rakho" cancelled the visit
KEEP = ["haan rakho", "haan rakh lo", "haan visit rakho", "haan visit confirm rakho", "ok rakhiye", "haan confirm",
        "ok confirm", "yes confirm it", "haan confirm hai", "haan confirm karo", "theek hai rakh do", "हाँ रखिए",
        "haan visit chahiye", "haan chahiye"]


@pytest.mark.parametrize("text", KEEP)
@pytest.mark.parametrize("question", QUESTIONS)
def test_keeping_the_visit_never_cancels_or_releases(demo_day, question, text):
    call = QUESTIONS[question](said("cancel"))
    call.send(text, kind="text")
    assert where("V04") == ("booked", "Asha", "11:00") and tickets("V04") == []
    assert call.last["call_open"]


@pytest.mark.parametrize("text", ["haan", "haan chahiye", "haan rakho", "haan confirm", "yes please", "theek hai"])
def test_the_same_words_are_a_yes_to_a_time(demo_day, text):
    call = offered_v07(said("unclear"), said("unclear"))
    call.send("Sounds good")
    assert call.last["outcome"]["reason_code"] == "check_time"  # "do you want 16:00? yes or no"
    call.send(text, kind="text")
    assert where("V07") == ("confirmed", "Bala", "16:00")
