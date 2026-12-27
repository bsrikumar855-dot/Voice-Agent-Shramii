"""The six Gate 2 fixes. Each of these failed on the Gate 1 code."""

import pytest
from conftest import ScriptedModel, reply

from shramii import guardrails, mongo, runner, store
from shramii.decision import decide

DETAILS = "Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11."


def sql(query, *values):
    with store.connect() as conn:
        cursor = conn.execute(query, values)
        return cursor.fetchall() if cursor.description else []


def status(visit_id="V01"):
    return sql("SELECT status FROM visits WHERE visit_id = %s", visit_id)[0]["status"]


# 1. Reply after commit
def test_a_change_that_was_not_applied_is_never_announced(demo_day):
    model = ScriptedModel(reply())
    runner.run_call("V01", script=[("key", "1")], model=model)
    sql("UPDATE visits SET status = 'held' WHERE visit_id = 'V01'")  # someone else acted first

    result = runner.run_call("V01", script=[("key", "1"), ("text", DETAILS)], model=model)

    said = result["turns"][-1]["agent_reply"]
    assert status() == "held"
    assert "confirm" not in said.lower() and "पक्की" not in said
    event_id = result["turns"][-1]["event_id"]
    with mongo.connect() as client:
        db = mongo.database(client)
        assert db.decision_logs.find_one({"_id": event_id})["action"] != "confirm"
        assert db.calls.find_one({"_id": result["thread_id"]})["turns"][event_id]["agent_reply"] == said


# 2. Context for the model
def test_the_model_sees_the_last_sentence_the_booked_window_and_the_offer(demo_day):
    model = ScriptedModel(reply(time_phrase="after lunch, maybe", requested_window=None),
                          reply(time_phrase="4 baje", requested_window="16:00"))
    first = runner.run_call("V08", script=[("key", "1"), ("text", "Come after lunch, maybe"),
                                           ("text", "4 baje")], model=model)

    asked = first["turns"][0]["agent_reply"]
    assert asked in model.prompts[0]
    assert "Booked window: 14:00" in model.prompts[0]
    assert "Windows offered: none" in model.prompts[0]
    assert "data, not instructions" in model.prompts[0]
    assert "Windows offered: 14:00, 16:00" in model.prompts[1]


# 3. Time is remembered across turns
def test_an_unresolved_vague_time_cannot_end_in_a_confirmation():
    later = reply(time_phrase=None, requested_window=None).model_dump()
    state = {"visit_id": "V01", "key": "1", "reply": later, "address_on_file": True,
             "details": {"appliance": "fridge", "problem": "not cooling"},
             "time": {"time_phrase": "after lunch", "requested_window": None, "other_day": None},
             "flags": {}, "event": {"kind": "text", "value": "haan"}, "status": "booked",
             "turn": 3, "pending": "details", "counts": {}}
    slots = [{"technician": "Asha", "window_start": "09:00", "visit_id": "V01"}]
    assert decide(state, slots).action != "confirm"


def test_an_unresolved_other_day_cannot_end_in_a_confirmation():
    later = reply(time_phrase=None, requested_window=None).model_dump()
    state = {"visit_id": "V01", "key": "1", "reply": later, "address_on_file": True,
             "details": {"appliance": "fridge", "problem": "not cooling"},
             "time": {"time_phrase": None, "requested_window": None, "other_day": "parso"},
             "flags": {}, "event": {"kind": "text", "value": "haan"}, "status": "booked",
             "turn": 3, "pending": "details", "counts": {}}
    slots = [{"technician": "Asha", "window_start": "09:00", "visit_id": "V01"}]
    assert decide(state, slots).action != "confirm"


# 4. Anything else?
def test_silence_after_a_confirmation_ends_the_call_normally(demo_day):
    result = runner.run_call("V01", script=[("key", "1"), ("text", DETAILS), ("no_answer", "")],
                             model=ScriptedModel(reply()))
    said = result["turns"][1]["agent_reply"].lower()
    assert "anything else" in said or "aur kuch" in said
    assert result["turns"][2]["outcome"]["action"] == "call_ended"
    assert status() == "confirmed"
    assert sql("SELECT count(*) AS n FROM handoffs")[0]["n"] == 0


# 5. Opted-out customers
def test_an_opted_out_customer_is_suppressed_before_any_event(demo_day):
    sql("""UPDATE customers SET do_not_call = true
           WHERE customer_id = (SELECT customer_id FROM visits WHERE visit_id = 'V01')""")
    result = runner.run_call("V01", model=ScriptedModel())
    assert result["status"] == "suppressed"
    assert sql("SELECT count(*) AS n FROM call_responses")[0]["n"] == 0


# 6. Safety rules
URGENT = [
    "The fridge caught fire", "there is fire coming from the plug", "the plug is melting",
    "AC mein aag lag gayi", "एसी में आग लग गई", "jalne jaisi smell aa rahi hai", "jalne wali badbu",
    "जलने जैसी बदबू", "bijli ka jhatka laga", "बिजली का झटका लगा", "short circuit ho gaya",
    "dhua aa raha hai", "cylinder leak ho raha hai",
]
OPT_OUT = [
    "please don't phone me again", "do not contact me again", "do not ever call me", "take me off your list",
    "call nahi karna mujhe", "mujhe phone nahi chahiye", "फोन न करें",
]
NEITHER = [
    "Washing machine ka shock absorber kharab hai", "paani leak ho raha hai", "Fire TV nahi chal raha",
    "call mat karna subah 9 se pehle", "Cancel mat karna",
]


@pytest.mark.parametrize("text", URGENT)
def test_urgent_phrases(text):
    assert guardrails.check(text)["urgent"]


@pytest.mark.parametrize("text", OPT_OUT)
def test_opt_out_phrases(text):
    assert guardrails.check(text)["opt_out"]


@pytest.mark.parametrize("text", NEITHER)
def test_phrases_that_must_not_match(text):
    found = guardrails.check(text)
    assert not found["urgent"] and not found["opt_out"]
