"""The full day, closing it twice, and the functions the dashboard shares with the script."""

import threading

import pytest
from conftest import ScriptedModel, reply
from test_cases import rows, state, tickets

from shramii import config, day, replies, runner, store, views


def test_the_full_day_matches_the_spec_and_closing_twice_changes_nothing(demo_day):
    calls = day.place_all_calls()
    assert [(c["visit_id"], c["attempt"]) for c in calls] == [
        *[(f"V{n:02d}", 1) for n in range(1, 11)], ("V03", 2), ("W01", 1), ("W03", 1)]
    report = day.finalize_day()
    assert day.compare(report) == []
    assert report["counts"] == {"confirmed": 6, "held": 4, "open": 2, "booked": 0}
    assert all(r["reason"] for r in [*report["visits"], *report["open_slots"], *report["waitlist"]])
    waiting = {r["waitlist_id"]: r["reason"] for r in report["waitlist"] if r["status"] == "waiting"}
    assert set(waiting) == {"W02", "W04"} and all("no 09:00 slot was released" in r for r in waiting.values())

    before = runner.fingerprint()
    assert day.finalize_day()["held_now"] == []
    assert runner.fingerprint() == before


def test_closing_holds_every_visit_nobody_confirmed(demo_day):
    runner.run_call("V01", script=[("key", "1")], model=ScriptedModel())  # called, never finished
    report = day.finalize_day()
    assert report["counts"] == {"confirmed": 0, "held": 10, "open": 2, "booked": 0}
    reasons = {r["visit_id"]: r["reason"] for r in report["visits"]}
    assert "not confirmed" in reasons["V01"] and "never called" in reasons["V02"]
    assert tickets("V02")[0]["thread_id"] is None and len(tickets("V01")) == 1
    runner.resolve(tickets("V02")[0]["handoff_id"], "confirm")
    assert state("V02")["status"] == "confirmed"


def test_the_same_event_sent_twice_at_once_counts_once(demo_day, monkeypatch):
    model = ScriptedModel(reply(), reply())
    monkeypatch.setattr(runner, "default_model", lambda: model)
    call = runner.start_call("V01")
    first = runner.send_turn(call["thread_id"], call["next_event_id"], "key", "1")
    barrier, results = threading.Barrier(2), []

    def click():
        barrier.wait(timeout=10)
        results.append(runner.send_turn(call["thread_id"], first["next_event_id"], "text",
                                        "Fridge thanda nahi, mandir ke paas, subah 9 baje"))

    threads = [threading.Thread(target=click) for _ in range(2)]
    [t.start() for t in threads]
    [t.join(timeout=30) for t in threads]
    assert sorted(r["replayed"] for r in results) == [False, True]
    assert results[0]["outcome"] == results[1]["outcome"] and model.calls == 1
    assert len(rows("SELECT 1 FROM call_responses")) == 2


def test_start_call_resumes_an_open_call_and_refuses_a_pointless_one(demo_day):
    call = runner.start_call("V02")
    assert call["status"] == "waiting" and call["agent_says"].endswith(replies.MENU)
    turn = runner.send_turn(call["thread_id"], call["next_event_id"], "key", "7")
    again = runner.start_call("V02")
    assert (again["thread_id"], again["next_event_id"]) == (call["thread_id"], turn["next_event_id"])
    ended = runner.send_turn(again["thread_id"], again["next_event_id"], "key", "7")
    assert not ended["call_open"]
    assert runner.start_call("V02")["status"] == "held"
    late = runner.send_turn(again["thread_id"], ended["next_event_id"], "key", "1")
    assert late["status"] == "ended"


def test_an_opted_out_customer_cannot_be_called(demo_day):
    call = runner.start_call("V09")
    runner.send_turn(call["thread_id"], call["next_event_id"], "text", "Do not call me again")
    assert runner.start_call("V09")["status"] == "suppressed"


def test_a_missing_key_does_not_hold_the_visit(demo_day):
    call = runner.start_call("V01")
    turn = runner.send_turn(call["thread_id"], call["next_event_id"], "key", "1")
    with pytest.raises(config.MissingSetting) as error:
        runner.send_turn(call["thread_id"], turn["next_event_id"], "text", "Fridge is not cooling")
    assert views.explain(error.value) == "SARVAM_API_KEY is missing. Add it to the .env file and try again."
    assert state("V01")["status"] == "booked" and len(rows("SELECT 1 FROM call_responses")) == 1


def test_schedule_lists_only_confirmed_visits_for_dispatch(demo_day, capsys):
    from shramii import cli

    runner.run_call("V01", model=ScriptedModel(reply()))
    assert cli.schedule() == 0
    dispatch = capsys.readouterr().out.split("confirmed visits only)")[1]
    assert "V01" in dispatch and "V02" not in dispatch


def test_changes_lists_what_moved(demo_day):
    before = views.starting_grid()
    with store.connect() as conn:
        assert views.changes(before, views.report(conn)["grid"]) == []
    runner.run_call("V02", model=ScriptedModel())
    assert views.changes(before, views.overview()["grid"]) == ["Bala 09:00: V02 booked → V02 held"]
