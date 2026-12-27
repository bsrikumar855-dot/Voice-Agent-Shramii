"""No database, no network, no key."""

import pytest
from conftest import ScriptedModel, reply
from pydantic import ValidationError

from shramii import guardrails
from shramii.decision import decide
from shramii.extraction import ExtractionFailed, extract

SLOTS = [{"technician": "Asha", "window_start": "09:00", "visit_id": "V01"}]


def state(key="1", **changes):
    model_reply = reply(**changes).model_dump()
    details = {k: model_reply[k] for k in ("appliance", "problem", "landmark") if model_reply[k]}
    return {"visit_id": "V01", "key": key, "reply": model_reply, "details": details,
            "address_on_file": True, "flags": {"urgent": False, "opt_out": False}}


@pytest.mark.parametrize("changes", [{}, {"time_phrase": None, "requested_window": None}, {"landmark": None}])
def test_complete_confirmation(changes):
    decision = decide(state(**changes), SLOTS)
    assert decision.action == "confirm"
    assert "09:00" in decision.reason


@pytest.mark.parametrize("current", [
    state(problem=None),
    state(requested_window="11:00", time_phrase="11 baje"),
    state(requested_window=None, time_phrase="lunch ke baad"),
    state(question="kitna charge hai?"),
    state(other_day="parso"),
    state(intent="cancel"),
    state(urgent=True),
    state(key=None),
])
def test_everything_else_is_not_built_yet(current):
    decision = decide(current, SLOTS)
    assert (decision.action, decision.reason) == ("hold", "hold: not built yet")


@pytest.mark.parametrize("text,flag", [
    ("There is a burning smell", "urgent"),
    ("Jalne ki smell aa rahi hai", "urgent"),
    ("प्लग से धुआं निकल रहा है", "urgent"),
    ("Gas leak ho rahi hai", "urgent"),
    ("Do not call me again", "opt_out"),
    ("Mujhe call mat karo", "opt_out"),
    ("मुझे कॉल मत करना", "opt_out"),
])
def test_guardrails_match(text, flag):
    assert guardrails.check(text)[flag]


@pytest.mark.parametrize("text", [
    "Jaldi aana", "जल्दी भेजिए", "AC gas refill chahiye", "Cancel mat karna",
    "Don't call before 10", "Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11.",
])
def test_guardrail_near_misses(text):
    assert guardrails.check(text) == {"urgent": False, "opt_out": False}


def test_cross_field_check_rejects_a_window_without_a_phrase():
    with pytest.raises(ValidationError):
        reply(time_phrase=None)


def test_model_is_tried_twice_in_total():
    recovering = ScriptedModel(TimeoutError(), reply())
    assert extract(recovering, "hello").appliance == "fridge"
    assert recovering.calls == 2

    failing = ScriptedModel(TimeoutError(), "not a reply", reply())
    with pytest.raises(ExtractionFailed):
        extract(failing, "hello")
    assert failing.calls == 2
