"""The evaluator must be able to fail, or its passes mean nothing."""

import copy

from shramii import evaluate

SCENARIOS = {s["id"]: s for s in evaluate._load("scenarios.json")["scenarios"]}
WRONG = {"V01": ("status", "held"), "V02": ("tickets", 0), "V04": ("waitlist", {"W01": "waiting"}),
         "V05": ("no_price", False), "V07": ("slot", "Dev 16:00"), "V10": ("open_reason", "something else")}


def test_right_expectations_pass_and_wrong_ones_fail(demo_day):
    for visit_id, (key, value) in WRONG.items():
        scenario = copy.deepcopy(SCENARIOS[visit_id])
        assert evaluate._verdict(evaluate._play(scenario, live=False)) == "PASS"
        scenario["turns"][-1]["expect"][key] = value
        assert evaluate._verdict(evaluate._play(scenario, live=False)) == "FAIL", f"{visit_id} {key}"


def test_a_turn_after_the_call_ended_is_untested(demo_day):
    scenario = copy.deepcopy(SCENARIOS["V02"])
    scenario["turns"].append({"kind": "key", "value": "1", "expect": {"status": "held"}})
    rows = evaluate._play(scenario, live=False)
    assert [row["result"] for row in rows] == ["PASS", "PASS", "UNTESTED"]
    assert evaluate._verdict(rows) == "UNTESTED"
