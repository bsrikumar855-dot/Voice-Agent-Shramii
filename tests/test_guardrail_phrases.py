"""Five further phrases per list, written after the patterns, plus extra near-misses."""

import pytest

from shramii import guardrails

NEW_URGENT = [
    "the wire behind the fridge is burnt",
    "geyser se chingariyan nikal rahi hain",
    "मीटर से धुआं उठ रहा है",
    "I felt a shock when I touched the washing machine",
    "gas ki tez badbu aa rahi hai",
]
NEW_OPT_OUT = [
    "stop ringing my number",
    "mera number list se hata do",
    "please no more calls",
    "मुझे दोबारा फोन मत कीजिएगा",
    "aage se phone mat lagana",
]
NEAR_MISSES = [
    "the ice in my freezer is melting",
    "AC gas refill karwana hai",
    "please don't call before 10",
    "गैस भरवानी है",
    "burner mein aag nahi lag rahi",
    "don't call that cooling",
    "the burner flame is very low",
    "the gas stove is not sparking",
    "gas geyser se paani leak ho raha hai",
    "abhi call mat karo, baad mein karna",
    "please don't call me right now",
    "अभी फोन मत करो, बाद में करना",
]
STILL_URGENT = ["the stove is in flames", "sparks from the gas stove", "gas stove se gas leak ho rahi hai"]
STILL_OPT_OUT = ["aaj ke baad call mat karna", "आज के बाद फोन मत करना"]


@pytest.mark.parametrize("text", STILL_URGENT)
def test_narrowing_kept_the_real_hazards(text):
    assert guardrails.check(text)["urgent"]


@pytest.mark.parametrize("text", STILL_OPT_OUT)
def test_narrowing_kept_the_real_opt_outs(text):
    assert guardrails.check(text)["opt_out"]


@pytest.mark.parametrize("text", NEW_URGENT)
def test_new_urgent_phrases(text):
    assert guardrails.check(text)["urgent"]


@pytest.mark.parametrize("text", NEW_OPT_OUT)
def test_new_opt_out_phrases(text):
    assert guardrails.check(text)["opt_out"]


@pytest.mark.parametrize("text", NEAR_MISSES)
def test_more_near_misses(text):
    found = guardrails.check(text)
    assert not found["urgent"] and not found["opt_out"]
