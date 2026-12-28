"""Reading times, yes and no from the customer's own words."""

import pytest

from shramii import words


@pytest.mark.parametrize("text,wanted,refused", [
    ("2", {"14:00"}, set()),
    ("2 baje", {"14:00"}, set()),
    ("do baje", {"14:00"}, set()),
    ("two o'clock", {"14:00"}, set()),
    ("2 to 4", {"14:00"}, set()),
    ("subah 9 se 11", {"09:00"}, set()),
    ("दोपहर 11 से 1 बजे", {"11:00"}, set()),
    ("शाम ४ बजे", {"16:00"}, set()),
    ("chaar baje aa jana", {"16:00"}, set()),
    ("make it eleven, not four", {"11:00"}, {"16:00"}),
    ("9 baje nahi 2 baje aana", {"14:00"}, {"09:00"}),
    ("Nahi, 4 baje nahi chalega", set(), {"16:00"}),
    ("not at 4", set(), {"16:00"}),
    ("char baje main busy hoon", set(), {"16:00"}),
    ("4 is too late", set(), {"16:00"}),
    ("chaar baje ghar pe koi nahi hoga", set(), {"16:00"}),
    ("9:30 baje", {"09:00"}, set()),
    ("between 9 and 11", {"09:00"}, set()),
    ("fridge 2 din se band hai, 11 baje aao", {"11:00"}, set()),
    ("do se chaar baje", {"14:00"}, set()),
    ("7 baje", {words.UNKNOWN}, set()),
    ("raat 9 baje", {words.UNKNOWN}, set()),
    ("9 baje raat ko", {words.UNKNOWN}, set()),
    ("9pm", {words.UNKNOWN}, set()),
    ("subah 4 baje", {words.UNKNOWN}, set()),
    ("4 in the morning", {words.UNKNOWN}, set()),
    ("shaam 9 baje", {words.UNKNOWN}, set()),
    ("12 am", {words.UNKNOWN}, set()),
    ("12 pm", {"11:00"}, set()),
    ("1 pm", {"11:00"}, set()),
    ("9 am", {"09:00"}, set()),
    ("subah ke 11 baje", {"11:00"}, set()),
    ("dopahar 12 baje", {"11:00"}, set()),
    ("dopahar 2 baje", {"14:00"}, set()),
    ("shaam ko 4 baje", {"16:00"}, set()),
    ("5 pm", {"16:00"}, set()),
    ("subah 9 ya shaam 4 baje", {"09:00", "16:00"}, set()),
    ("raat 2 baje se band hai, 11 baje aana", {"11:00"}, set()),
])
def test_hours_are_read(text, wanted, refused):
    assert words.read_times(text) == (wanted, refused)


@pytest.mark.parametrize("text", [
    "Haan, kar do", "de do", "yes do that", "bata do", "ek baar aur", "one more thing",
    "fridge 2 din se kharab hai", "1.5 ton AC", "gali number 4 ke paas", "Rs 299", "2 AC hain",
    "Fridge thanda nahi ho raha, mandir ke paas",
])
def test_these_are_not_times(text):
    assert words.read_times(text) == (set(), set())


@pytest.mark.parametrize("text,no,yes", [
    ("no", True, False), ("Nahi", True, False), ("no, that won't work", True, False),
    ("ye nahi chalega", True, False), ("haan", False, True), ("theek hai, kar do", False, True),
    ("जी हाँ", False, True), ("theek nahi hai", False, False), ("hmm", False, False),
    ("fridge thanda nahi ho raha", False, False),
])
def test_yes_and_no(text, no, yes):
    assert (words.is_plain_no(text), words.is_clear_yes(text)) == (no, yes)


@pytest.mark.parametrize("text,asks", [
    ("cancel it", True), ("cancel kar do", True), ("कैंसल कर दो", True), ("Cancel mat karna", False),
    ("cancel nahi karna", False), ("don't cancel", False), ("mat cancel karo", False), ("haan", False),
    ("no need to cancel", False), ("cancel kyun karun", False), ("cancel karne ki zaroorat nahi hai", False),
    ("Is there any fee if I cancel?", False), ("cancel it, I will not be home", True),
])
def test_cancel_words(text, asks):
    assert words.asks_to_cancel(text) is asks


@pytest.mark.parametrize("text,away", [
    ("Actually, I will not be home", True), ("I won't be home tomorrow", True), ("ghar pe nahi rahunga", True),
    ("main bahar rahunga", True), ("Can you come Friday?", False),
])
def test_away(text, away):
    assert words.says_away(text) is away


@pytest.mark.parametrize("text,model,current,expected", [
    ("ठीक है", "hinglish", "en", "hi"), ("theek hai", "hi", "en", "hinglish"), ("fine", "en", "hinglish", "en"),
    ("", None, "hi", "hinglish"),
])
def test_language_follows_the_script(text, model, current, expected):
    assert words.reply_language(text, model, current) == expected
