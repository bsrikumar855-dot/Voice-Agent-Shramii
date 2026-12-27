"""Urgent and opt-out patterns. They run before the model on every text turn.

Devanagari patterns are plain substrings: \\b does not work next to vowel signs.
"""

import re

URGENT = [
    # English
    r"\bburn(ing|t)\b", r"\bsmok(e|ing)\b", r"\bspark(s|ing)?\b", r"\b(electric )?shock\b",
    r"\bgas\b.{0,20}\b(leak\w*|smell\w*)\b", r"\b(leak\w*|smell\w*)\b.{0,10}\bgas\b",
    # Hinglish
    r"\bjal(ne|ane) ki\b", r"\bjal (raha|rahi|rahe|gaya|gayi)\b", r"\bdh?u(a|aa)n\b", r"\bchinga+ri\b",
    r"\bcurrent (lag|mar|maar|aa raha)\w*",
    # Hindi
    "जलने की", "जल रहा", "जल रही", "जल गया", "जल गई", "धुआं", "धुआँ", "धुंआ", "चिंगारी",
    "करंट लग", "करंट मार", "करंट आ", "गैस लीक", "गैस रिस", "गैस की बदबू", "गैस की गंध",
]

OPT_OUT = [
    # English
    r"\b(do not|don'?t|never) call( me)?\b(?!.{0,12}\b(before|after|until)\b)",
    r"\bstop calling\b", r"\bremove my number\b",
    # Hinglish
    r"\b(call|phone|fone) (mat|na) (karo|karna|kariye|karein|kijiye|kijiyega)\b",
    r"\b(dobara|phir se|aage se) (call|phone|fone) (mat|na)\b",
    # Hindi
    "कॉल मत कर", "कॉल मत की", "कॉल न करें", "कॉल ना कर", "फोन मत कर", "फ़ोन मत कर", "फोन मत की", "फ़ोन मत की",
]


def _matches(patterns: list[str], text: str) -> bool:
    lowered = text.lower().replace("’", "'")
    return any(re.search(pattern, lowered) for pattern in patterns)


def check(text: str) -> dict[str, bool]:
    return {"urgent": _matches(URGENT, text), "opt_out": _matches(OPT_OUT, text)}
