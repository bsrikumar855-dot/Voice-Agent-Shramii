"""More on the edge cases: what the agent says, what a person reads, and mixed requests."""

import pytest
from conftest import ScriptedModel
from test_cases import Call, said, state, tickets, where
from test_edge_cases import confirmed_v01, offered_v07

from shramii import runner, seed, store


def reason(call):
    return call.last["outcome"]["reason"]


def test_a_danger_only_the_ai_noticed_is_urgent(demo_day):
    call = Call("V06", said("give_details", appliance="fridge", problem="compressor exploded", urgent=True))
    call.send("1")
    call.send("Compressor phat gaya, zor ki awaaz aayi")
    assert where("V06")[0] == "held" and tickets("V06")[0]["priority"] == "urgent"
    assert "Compressor phat gaya" in reason(call)  # a person can see which danger


def test_an_unknown_question_tells_a_person_what_was_asked(demo_day):
    call = confirmed_v01(said("question", question="total repair cost"))
    call.send("Total kitna lagega?")
    assert reason(call) == ("V01 asked “Total kitna lagega?”; the FAQ has no answer, so a person will follow up. "
                            "The visit stays confirmed.")
    assert tickets("V01")[0]["reason"] == "V01 asked “Total kitna lagega?”; the FAQ has no answer."


def test_a_confirmation_says_what_the_technician_will_find(demo_day):
    assert reason(confirmed_v01()) == "V01 confirmed at 09:00: fridge, not cooling, near the temple."


def test_opting_out_before_confirming_still_holds(demo_day):
    call = Call("V01")
    call.send("1")
    call.send("do not call me again")
    assert where("V01")[0] == "held" and tickets("V01")[0]["blocks_visit"]


def test_opting_out_after_confirming_opens_a_ticket_that_blocks_nothing(demo_day):
    call = confirmed_v01()
    call.send("do not call me again")
    assert [(t["reason_code"], t["blocks_visit"]) for t in tickets("V01")] == [("opt_out", False)]
    assert not call.last["call_open"] and "contact" not in call.last["agent_reply"]


def test_danger_and_opting_out_after_confirming_still_holds(demo_day):
    call = confirmed_v01()
    call.send("There is a burning smell, and do not call me again")
    assert where("V01")[0] == "held" and tickets("V01")[0]["priority"] == "urgent"


def test_a_person_and_a_question_make_one_ticket(demo_day):
    call = Call("V01", said("needs_person", question="who do I complain to"))
    call.send("I want to complain, who do I talk to?")
    assert [t["reason_code"] for t in tickets("V01")] == ["needs_person"]
    assert "I want to complain" in tickets("V01")[0]["reason"]


def test_call_later_after_key_2_does_not_cancel(demo_day):
    call = Call("V04", said("call_later"))
    call.send("2")
    call.send("abhi busy hoon, baad mein")
    assert where("V04") == ("booked", "Asha", "11:00") and not call.last["call_open"]
    with store.connect() as conn:
        assert store.BookingStore(conn).pending_retries() == ["V04"]


def test_yes_to_an_offer_at_night_is_not_a_yes(demo_day):
    call = offered_v07(said("unclear"), said("confirm"))
    call.send("hmm")
    call.send("haan, raat 9 baje")
    assert where("V07")[1:] == ("Asha", "14:00") and state("V07")["waitlist"]["W03"] == "waiting"


@pytest.mark.parametrize("words", ["raat 9 baje aana", "7 am"])
def test_a_time_outside_working_hours_gets_real_openings(demo_day, words):
    call = Call("V01", said("give_details", appliance="fridge", problem="not cooling", time_phrase=words))
    call.send("1")
    call.send(f"Fridge kharab hai, {words}")
    assert call.last["outcome"]["offered"] == ["09:00", "16:00"]


def test_the_same_full_time_can_be_asked_about_again_after_a_move(demo_day):
    call = offered_v07(said("confirm", requested_window="16:00"),
                       said("reschedule", time_phrase="9 baje", requested_window="09:00"))
    call.send("Haan")
    call.send("9 baje nahi ho sakta kya, 9 baje?")
    assert where("V07")[1:] == ("Bala", "16:00") and state("V07")["tickets"] == 0


def test_an_old_demo_day_saves_nothing_and_places_no_calls(demo_day, monkeypatch):
    monkeypatch.setattr(seed, "tomorrow", lambda: demo_day["service_date"] + seed.timedelta(days=1))
    result = runner.run_call("V01", script=[("key", "1")], model=ScriptedModel())
    assert (result["status"], result["turns"]) == ("out_of_date", [])
    assert where("V01")[0] == "booked"


class RecordingFaq:
    def __init__(self):
        self.asked = []

    def lookup(self, question, language):
        self.asked.append(question)
        return {"answer": None, "evidence": {"question": question, "top": [], "choice": "NONE", "reason": "stub"}}


def test_the_faq_and_the_person_get_the_customers_own_words(demo_day, monkeypatch):
    """Seen live: the AI shortened a question to "price", so the FAQ found nothing and the log said nothing."""
    from shramii import rag

    faq = RecordingFaq()
    monkeypatch.setattr(rag, "shared", lambda: faq)
    call = confirmed_v01(said("question", question="price"))
    call.send("Sirf dekhne ka kitna lete ho?")
    assert faq.asked == ["Sirf dekhne ka kitna lete ho?"]
    assert "“Sirf dekhne ka kitna lete ho?”" in reason(call) and "Sirf dekhne" in tickets("V01")[0]["reason"]


@pytest.mark.parametrize("question", [None, "talk to a real person"])
def test_asking_for_a_person_after_confirming_keeps_the_visit(demo_day, question):
    call = confirmed_v01(said("needs_person", question=question, language="en"))
    call.send("I want to talk to a real person")
    assert where("V01") == ("confirmed", "Asha", "09:00")
    assert [(t["reason_code"], t["blocks_visit"]) for t in tickets("V01")] == [("needs_person", False)]
    assert "A person will contact you" in call.last["agent_reply"]
    assert "I don't have that information" not in call.last["agent_reply"] and not call.last["call_open"]
    assert "stays confirmed" in reason(call) and "I want to talk to a real person" in reason(call)
