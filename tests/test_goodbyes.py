"""The last words of a call, in the ways people really say them."""

import pytest
from test_cases import said, where
from test_edge_cases import confirmed_v01

from shramii import words

DONE = ["No, that is all.", "Nothing else.", "That's all.", "Nahi, bas itna hi", "aur kuch nahi", "नहीं, बस इतना ही।", "और कुछ नहीं।",
        "नहीं, थैंक यू।", "இல்ல, அவ்வளவுதான்.", "வேற எதுவும் இல்ல.", "இல்ல, நன்றி.", "இல்லைங்க, தேங்க்ஸ்."]
NOT_DONE = ["No, cancel it.", "No, I have a question.", "नहीं, 4 बजे आना।", "இல்ல, 4 மணிக்கு வாங்க.", "இல்ல, கேன்சல் பண்ணுங்க.", "हाँ", "ஆமா"]


@pytest.mark.parametrize("text", DONE)
def test_a_goodbye_ends_the_call_whatever_the_ai_says(demo_day, text):
    call = confirmed_v01(said("cancel"))
    call.send(text)
    assert where("V01") == ("confirmed", "Asha", "09:00") and not call.last["call_open"]


@pytest.mark.parametrize("text", NOT_DONE)
def test_these_are_not_goodbyes(text):
    assert not words.is_only_no(text)
