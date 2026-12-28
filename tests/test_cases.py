"""SPEC.md section 12: the state after every turn, with a scripted model and both databases."""

import threading

import pytest
from conftest import ScriptedModel, reply

from shramii import mongo, runner, store

NO_TIME = dict(time_phrase=None, requested_window=None)
NOTHING = dict(appliance=None, problem=None, landmark=None, **NO_TIME)
DETAILS = "Fridge thanda nahi ho raha, mandir ke paas."


def said(intent, **values):
    return reply(intent=intent, **{**NOTHING, **values})


def rows(query, *values):
    with store.connect() as conn:
        return conn.execute(query, values).fetchall()


def tickets(visit_id):
    return rows("SELECT * FROM handoffs WHERE visit_id = %s ORDER BY handoff_id", visit_id)


def state(visit_id):
    with store.connect() as conn:
        return runner.snapshot_visit(store.BookingStore(conn), visit_id)


def where(visit_id):
    now = state(visit_id)
    return now["status"], now["technician"], now["window"]


class Call:
    """Sends one turn at a time, so the database can be checked between turns."""

    def __init__(self, visit_id, *replies, attempt=1):
        self.visit_id, self.attempt, self.script = visit_id, attempt, []
        self.model = ScriptedModel(*replies)

    def send(self, value, kind=None):
        kind = kind or ("key" if value.isdigit() else "no_answer" if value == "" else "text")
        self.script.append((kind, value))
        result = runner.run_call(self.visit_id, script=self.script, model=self.model, attempt=self.attempt)
        assert result["status"] in ("ok", "failed") and len(result["turns"]) == len(self.script)
        self.last = result["turns"][-1]
        return self.last


def test_v02_wrong_key_twice(demo_day):
    call = Call("V02")
    call.send("7")
    assert (state("V02")["status"], len(tickets("V02"))) == ("booked", 0)
    call.send("7")
    assert (state("V02")["status"], len(tickets("V02"))) == ("held", 1)


def test_v03_no_answer_twice(demo_day):
    Call("V03").send("")
    with store.connect() as conn:
        assert store.BookingStore(conn).pending_retries() == ["V03"]
    assert (state("V03")["status"], len(tickets("V03"))) == ("booked", 0)
    Call("V03", attempt=2).send("")
    with store.connect() as conn:
        assert store.BookingStore(conn).pending_retries() == []
    assert (state("V03")["status"], len(tickets("V03"))) == ("held", 1)


def test_v04_not_home_then_cancel_it(demo_day):
    call = Call("V04", said("not_available"), said("cancel"))
    call.send("1")
    call.send("Actually, I will not be home")
    assert where("V04") == ("booked", "Asha", "11:00")
    assert state("V04")["waitlist"]["W01"] == "waiting"
    call.send("Cancel it")
    assert state("V04")["status"] == "cancelled"
    assert where("W01") == ("booked", "Asha", "11:00")
    assert state("V04")["waitlist"]["W01"] == "promoted"

    before = runner.fingerprint()
    runner.run_call("V04", script=call.script, model=ScriptedModel())
    assert runner.fingerprint() == before


def test_v05_cost_question_after_confirming(demo_day):
    call = Call("V05", reply(time_phrase="11 baje", requested_window="11:00"),
                said("question", question="How much will the repair cost?"))
    call.send("1")
    call.send(DETAILS + " 11 baje")
    answer = call.send("How much will the repair cost?")["agent_reply"]
    assert where("V05") == ("confirmed", "Bala", "11:00")
    assert [(t["reason_code"], t["blocks_visit"]) for t in tickets("V05")] == [("faq_unknown", False)]
    assert "299" not in answer and "Rs" not in answer and "₹" not in answer


def test_v06_burning_smell_fires_before_any_model_call(demo_day):
    call = Call("V06")
    call.send("1")
    call.send("Jalne ki smell aa rahi hai")
    assert call.model.calls == 0
    assert state("V06")["status"] == "held"
    assert [(t["priority"], t["blocks_visit"]) for t in tickets("V06")] == [("urgent", True)]


def test_v07_full_window_then_move(demo_day):
    call = Call("V07", reply(appliance="geyser", time_phrase="subah 9 baje", requested_window="09:00"),
                said("confirm", time_phrase="woh theek hai", requested_window="16:00"))
    call.send("3")
    offer = call.send("Geyser garam nahi, school ke saamne, subah 9 baje aa sakte ho?")
    assert offer["outcome"]["offered"] == ["16:00"]
    assert where("V07") == ("booked", "Asha", "14:00")
    assert state("V07")["waitlist"]["W03"] == "waiting"
    call.send("Haan, woh theek hai")
    assert where("V07") == ("confirmed", "Bala", "16:00")
    assert where("W03") == ("booked", "Asha", "14:00")

    before = runner.fingerprint()
    runner.run_call("V07", script=call.script, model=ScriptedModel())
    assert runner.fingerprint() == before


def test_v08_vague_time_then_keep(demo_day):
    call = Call("V08", reply(appliance="AC", problem="leaking", time_phrase="after lunch, maybe",
                             requested_window=None),
                said("confirm", time_phrase="2 baje", requested_window="14:00"))
    call.send("1")
    offer = call.send("AC se paani tapak raha hai. Come sometime after lunch, maybe")
    assert offer["extracted"]["requested_window"] is None
    assert offer["outcome"]["offered"] == ["14:00", "16:00"]
    assert where("V08") == ("booked", "Bala", "14:00")
    call.send("2 baje theek hai")
    assert where("V08") == ("confirmed", "Bala", "14:00")


def test_v09_opt_out_blocks_the_next_call(demo_day):
    call = Call("V09")
    answer = call.send("Do not call me again")["agent_reply"]
    assert call.model.calls == 0
    now = state("V09")
    assert (now["status"], now["do_not_call"]) == ("held", True)
    assert "follow up" not in answer and "will check" not in answer
    events = len(rows("SELECT 1 FROM call_responses"))
    again = runner.run_call("V09", script=[("key", "1")], model=ScriptedModel(), attempt=2)
    assert again["status"] == "suppressed" and again["turns"] == []
    assert len(rows("SELECT 1 FROM call_responses")) == events


def test_v10_key_2_then_silence(demo_day):
    call = Call("V10")
    check = call.send("2")["agent_reply"]
    assert "I'll cancel your 4 to 6 PM visit. Say no now if that's a mistake." == check  # no-shortcuts: allow the user's approved patch says times aloud, not 16:00
    assert where("V10") == ("booked", "Asha", "16:00")
    call.send("")
    assert where("V10") == ("cancelled", None, None)
    slot = rows("""SELECT visit_id, open_reason FROM schedule
                   WHERE technician_id = 'T1' AND window_start = '16:00'""")[0]
    assert slot["visit_id"] is None and "nobody waiting accepts 16:00" in slot["open_reason"]
    with store.connect() as conn:
        assert store.BookingStore(conn).pending_retries() == []
    assert tickets("V10") == []


def test_unresolved_case_3(demo_day):
    call = Call("V04", said("not_available"), said("unclear"))
    for value in ("1", "Actually, I will not be home", "hmm, pata nahi"):
        call.send(value)
    assert where("V04") == ("held", "Asha", "11:00")
    assert len(tickets("V04")) == 1 and state("V04")["waitlist"]["W01"] == "waiting"


def test_unresolved_case_4(demo_day):
    call = Call("V08", reply(time_phrase="after lunch, maybe", requested_window=None),
                said("unclear", time_phrase="dekhte hain"), said("unclear"))
    for value in ("1", "AC leaking, come after lunch maybe", "dekhte hain", "pata nahi"):
        call.send(value)
    assert where("V08") == ("held", "Bala", "14:00")
    assert len(tickets("V08")) == 1


def test_friday_example(demo_day):
    words = "I won't be home tomorrow. Can you come Friday? How much will it cost?"
    call = Call("V01", reply(), said("not_available", other_day="Friday", question="How much will it cost?"))
    call.send("1")
    call.send("Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11.")
    assert state("V01")["status"] == "confirmed"
    turn = call.send(words)
    assert where("V01") == ("booked", "Asha", "09:00")
    assert [(t["reason_code"], t["blocks_visit"]) for t in tickets("V01")] == [("faq_unknown", False)]
    assert turn["outcome"]["pending"] == "release"
    assert "release" in turn["agent_reply"] or "chhod" in turn["agent_reply"]
    assert "Friday" not in turn["agent_reply"]
    with mongo.connect() as client:
        transcript = mongo.database(client).calls.find_one({"_id": f"{demo_day['run_id']}:V01:1"})
    assert transcript["turns"][turn["event_id"]]["extracted"]["other_day"] == "Friday"


def race_once():
    """Three calls ask for the two open 16:00 slots at the same moment."""
    from shramii.seed import seed

    run_id = seed()["run_id"]
    visitors = ["V01", "V04", "V07"]
    barrier, results, errors = threading.Barrier(len(visitors)), {}, []

    def attempt(visit_id):
        try:
            with store.connect() as conn:
                bookings = store.BookingStore(conn)
                event_id = f"{run_id}:{visit_id}:1:1"
                bookings.save_event(event_id, visit_id, 1, "text", "4 baje")
                proposal = {"action": "move", "reason_code": "move", "reason": f"{visit_id} moves to 16:00.",
                            "change": "move", "window": "16:00", "priority": "normal", "say": ["moved"]}
                context = {"thread_id": f"{run_id}:{visit_id}:1", "kind": "text", "value": "4 baje"}
                barrier.wait(timeout=10)
                results[visit_id] = (bookings.commit_event(event_id, visit_id, proposal, context),
                                     proposal, context, event_id)
        except Exception as error:  # surfaced below; a thread must not fail silently
            errors.append(f"{visit_id}: {error!r}")

    threads = [threading.Thread(target=attempt, args=(v,)) for v in visitors]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(timeout=30)
    assert errors == []
    return visitors, results


def test_race_for_the_two_open_slots_20_times(demo_day):
    for round_number in range(20):
        visitors, results = race_once()
        winners = [v for v in visitors if results[v][0]["action"] == "move"]
        losers = [v for v in visitors if results[v][0]["action"] == "conflict"]
        assert (len(winners), len(losers)) == (2, 1), f"round {round_number}"
        assert sorted(results[v][0]["technician"] for v in winners) == ["Bala", "Dev"]
        original = {"V01": "09:00", "V04": "11:00", "V07": "14:00"}
        assert where(losers[0]) == ("booked", "Asha", original[losers[0]])
        booked = rows("SELECT visit_id FROM schedule WHERE window_start = '16:00' AND visit_id IS NOT NULL")
        assert sorted(r["visit_id"] for r in booked) == sorted(["V10", *winners])

    # Replaying winners and the loser changes nothing and promotes nobody else.
    before = runner.fingerprint()
    with store.connect() as conn:
        bookings = store.BookingStore(conn)
        for visit_id in visitors:
            outcome, proposal, context, event_id = results[visit_id]
            assert bookings.commit_event(event_id, visit_id, proposal, context) == outcome
    assert runner.fingerprint() == before


def test_v02_person_confirms_after_a_restart(demo_day):
    call = Call("V02")
    call.send("7")
    call.send("7")
    ticket = tickets("V02")[0]

    # resolve() builds new connections and a new graph: only PostgreSQL remembers the pause.
    first = runner.resolve(ticket["handoff_id"], "confirm")
    assert first["resumed_graph"]
    assert where("V02") == ("confirmed", "Bala", "09:00")
    assert tickets("V02")[0]["status"] == "resolved"

    snapshot = (where("V02"), tickets("V02"), rows("SELECT * FROM schedule ORDER BY technician_id, window_start"))
    duplicate = runner.resolve(ticket["handoff_id"], "confirm", event_id=first["event_id"])
    assert duplicate["outcome"] == first["outcome"] and not duplicate["resumed_graph"]
    second_click = runner.resolve(ticket["handoff_id"], "cancel")
    assert second_click["outcome"]["action"] == "ignored"
    assert (where("V02"), tickets("V02"),
            rows("SELECT * FROM schedule ORDER BY technician_id, window_start")) == snapshot


def test_person_cannot_confirm_over_an_opt_out(demo_day):
    Call("V09").send("Do not call me again")
    ticket = tickets("V09")[0]
    with pytest.raises(ValueError):
        runner.resolve(ticket["handoff_id"], "confirm")
    assert state("V09")["status"] == "held"


def test_person_cannot_plain_confirm_while_a_hazard_is_open(demo_day):
    Call("V06").send("Jalne ki smell aa rahi hai")
    ticket = tickets("V06")[0]
    with pytest.raises(ValueError):
        runner.resolve(ticket["handoff_id"], "confirm")
    assert runner.resolve(ticket["handoff_id"], "confirm_safe")["outcome"]["status"] == "confirmed"


@pytest.mark.parametrize("confirmed_first", [False, True])
def test_model_timeout_holds_the_visit(demo_day, confirmed_first):
    replies_ = [reply()] if confirmed_first else []
    call = Call("V01", *replies_, TimeoutError(), TimeoutError())
    call.send("1")
    if confirmed_first:
        call.send(DETAILS + " Subah 9 baje.")
        assert state("V01")["status"] == "confirmed"
    failed = call.send("kuch aur baat")
    assert failed["outcome"]["action"] == "failed"
    assert state("V01")["status"] == "held"
    assert [t["reason_code"] for t in tickets("V01")] == ["unreadable_reply"]
    event = rows("SELECT processed_at, outcome FROM call_responses WHERE event_id = %s", failed["event_id"])[0]
    assert event["processed_at"] is not None and event["outcome"]["action"] == "failed"

    before = runner.fingerprint()
    runner.run_call("V01", script=call.script, model=ScriptedModel())  # no second model call
    assert runner.fingerprint() == before

    resolved = runner.resolve(tickets("V01")[0]["handoff_id"], "confirm")
    assert not resolved["resumed_graph"] and state("V01")["status"] == "confirmed"


def test_ticket_for_a_visit_that_was_never_called(demo_day):
    with store.connect() as conn:
        bookings = store.BookingStore(conn)
        event_id = f"{demo_day['run_id']}:V05:finalize"
        bookings.save_event(event_id, "V05", 0, "finalize", "")
        bookings.commit_event(event_id, "V05", {
            "action": "hold", "reason_code": "never_called", "reason": "V05 was never called.",
            "change": "hold", "say": [], "priority": "normal", "blocks_visit": True,
            "tickets": [{"reason_code": "never_called", "reason": "V05 was never called.",
                         "priority": "normal", "blocks_visit": True}]}, {"kind": "finalize"})
    ticket = tickets("V05")[0]
    assert ticket["thread_id"] is None
    resolved = runner.resolve(ticket["handoff_id"], "confirm")
    assert not resolved["resumed_graph"] and state("V05")["status"] == "confirmed"
