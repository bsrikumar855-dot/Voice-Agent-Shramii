"""Urgent and opt-out patterns. They run before the model on every text turn.

Text is lower-cased and the Devanagari nukta removed, so "फ़ोन" and "फोन" match alike.
Devanagari patterns are plain substrings: \\b does not work next to vowel signs.
"""

import re
import unicodedata

from shramii import tamil

# Things that can burn or melt. "ice is melting" in a fridge is not a hazard.
_ELECTRIC = r"(plug|wir(e|ing)|cable|cord|socket|switch|board|adapter|taar|प्लग|तार|सॉकेट|स्विच|बोर्ड)\w*"

GAS = [
    r"\b(gas|lpg|cylinder|silinder)\b(?:(?!\b(paani|pani|water)\b).){0,25}?\b(leak\w*|smell\w*|badbu|boo|gandh|mehak|ris)\b",
    r"\b(leak\w*|smell\w*)\b.{0,10}\b(gas|lpg|cylinder)\b",
    r"(गैस|सिलेंडर|सिलिंडर).{0,25}(लीक|रिस|बदबू|गंध|महक)",
]

HAZARD = [
    # Fire. Bare "fire" is not enough: "Fire TV".
    r"\b(on fire|(caught|catch(es|ing)?|takes?|took) (on )?fire|in(to)? flames)\b",
    r"\bflames? (\w+ )?(coming|came|shooting)\b",
    r"\bfire\b.{0,15}\b(coming|came|broke)\b", r"\bfire (from|out of|in the)\b",
    r"\bthere('s| is| was)? (a )?fire\b(?! ?(tv|stick))",
    r"\ba+g (\w+ )?(?<!nahi )(?<!nahin )(lag|pakad|nikal)\w*",
    r"आग (?!नहीं)(\S+ )?(लग|पकड|निकल)", r"लपट",
    # Burning and melting
    r"\bburn(ing|t)\b",
    r"\bjal(ne|ane) (ki|ka|jaisi|jaisa|jaise|wali|wala|si|sa)\b", r"\bjal (raha|rahi|rahe|gaya|gayi|gaye)\b",
    r"जलने (की|का|जैसी|जैसा|वाली|वाला|सी)", r"जल (रह|गय|गई)",
    rf"\b{_ELECTRIC}.{{0,20}}\b(melt\w*|pighal\w*)", rf"\b(melt\w*|pighal\w*)\b.{{0,20}}{_ELECTRIC}",
    r"(प्लग|तार|सॉकेट|स्विच).{0,20}पिघल",
    # Smoke, sparks, short circuit
    r"\bsmok(e|es|ing|y)\b", r"\bdhua+n?\b", r"धु[ँं]?(आ|वा)",
    r"(?<!not )(?<!no )\bspark(s|ing|ed)?\b(?! (nahi|nahin))", r"\bchinga+ri\w*", r"चि(ं|न)गारी",
    r"\bsho?a?rt[ -]?circuit\w*", r"शॉर्ट ?सर्किट",
    # Shock. "shock absorber" is a machine part.
    r"\bshocks?\b(?![ -]?(absorb|proof|mount))", r"\b(got|getting|get) (an? )?(electric )?shocked\b", r"\belectrocut\w*",
    r"\bcurrent (lag|mar|maar|aa raha)\w*", r"\bjha?t(a)?k(a|e) (lag|maar|mar)\w*",
    r"\b(bijli|current|electric)\b.{0,15}\bjha?tk\w*", r"करंट (लग|मार|आ)", r"(बिजली|करंट).{0,15}झटक", r"झटक(ा|े) (लग|मार)",
]

_VERB = r"(call|calls|phone|ring|contact|disturb|message|text)(ing|s)?"
# "call mat karna subah 9 se pehle" is about timing, not an opt-out. "aaj ke baad" is not.
_TIMING = re.compile(
    r"(\d\s*(am|pm|baje|o'?clock)?\s*(se )?(pehle|pahle|baad|tak|ke baad)\b)"
    r"|\b(before|after|until|till|between)\b\s+(\d|noon|lunch)"
    r"|\b(subah|dopahar|shaam|raat|morning|evening|night|lunch)\b"
    r"|([0-9०-९]\s*(बजे|से पहले|के बाद|तक))|(सुबह|दोपहर|शाम|रात|लंच)"
    # "Not right now" is a request to ring later, not an opt-out. "abhi ke baad" still is one.
    r"|\babhi\b(?! ke baad)|\bbaad (mein|me)\b|\bright now\b|अभी(?! के बाद)|बाद में"
)

OPT_OUT = [
    # English
    r"\b(do not|don'?t|never)\b( \w+)? (call|phone|ring|contact)\w*\b.{0,20}\b(again|ever)\b",
    r"\b(never|don'?t ever|do not ever) (call|phone|ring|contact)\b",
    rf"\b(do not|don'?t|never|stop|quit|no more)\b( ever)? {_VERB}(?=\s+(me|us|again|any ?more|this number|my number)\b|\s*([.!,]|$))",
    r"\b(remove|delete|take) (me|my number)\b.{0,15}\b(list|calls?)\b", r"\b(remove|delete) my number\b",
    r"\bunsubscribe\b",
    # Hinglish
    r"\b(call|calls|phone|fone) (mat|na|nahi|nahin) (karo|karna|kariye|karein|karen|kijiye|kijiyega|kiya karo|chahiye|lagana|lagao|lagaiye|lagayen)\b",
    r"\b(mat|na) (call|phone|fone) (karo|karna|kariye|karein|kijiye|lagana|lagao|lagaiye)\b",
    r"\b(mera|apna) (phone |mobile )?number\b.{0,20}\b(hata|nikal|delete|remove)\w*",
    # Hindi
    r"(कॉल|काल|फोन) (मत|न|ना|नहीं) (करें|करना|करो|करिए|करिएगा|कीजिए|कीजिएगा|किया करो|चाहिए|लगाना|लगाओ|लगाइए|लगाएं)",
    r"(मत|न) (कॉल|फोन) (करें|करना|करो|कीजिए)",
    r"(मेरा|अपना) (फोन |मोबाइल )?नंबर.{0,20}(हटा|निकाल)",
]


# With "don't call", these mean for good, even if the sentence also mentions a time.
_FOR_GOOD = re.compile(r"\b(dobara|dubara|again|ever|never|kabhi)\b|दोबारा|दुबारा|कभी")

# An AC or fridge losing its cooling gas is an ordinary repair. A smell or cooking gas is not.
_COOLING = re.compile(r"\b(ac|a\.c|air ?conditioner|fridge|refrigerator|freezer|cooler)\b|एसी|फ्रिज|फ्रीजर")
_NOT_REFRIGERANT = re.compile(
    r"\b(smell\w*|badbu|boo|gandh|mehak|lpg|cylinder|silinder|stove|chulha|chulhe|burner|geyser|kitchen|pipeline)\b"
    r"|बदबू|गंध|महक|सिलेंडर|सिलिंडर|चूल्ह|रसोई"
    r"|\b(ac|fridge) ke (paas|peeche|side)\b|\b(near|behind|beside|next to) (the |my )?(ac|fridge)\b")


# Speech is written down in mixed script: "मुझे call मत करना", "गैस की smell".
_MIXED = {"call": "कॉल", "phone": "फोन", "gas": "गैस", "smell": "गंध", "leak": "लीक", "current": "करंट"}
_MIXED_WORD = re.compile(rf"\b({'|'.join(_MIXED)})\b")
_WRITTEN_IN_HINDI = {"स्मेल": "गंध", "स्पार्क": "चिंगारी", "बर्निंग": "जलने की"}


def normalise(text: str) -> str:
    decomposed = unicodedata.normalize("NFD", text.lower().replace("’", "'"))
    lowered = unicodedata.normalize("NFC", decomposed.replace("\u093c", "")).replace("।", ".")
    if re.search(r"[\u0900-\u097f]", lowered):
        lowered = _MIXED_WORD.sub(lambda m: _MIXED[m[1]], lowered)
        for english, hindi in _WRITTEN_IN_HINDI.items():
            lowered = lowered.replace(english, hindi)
    return tamil.to_rule_words(lowered) if tamil.is_tamil(lowered) else lowered


def _matches(patterns: list[str], text: str) -> bool:
    return any(re.search(pattern, text) for pattern in patterns)


def check(text: str) -> dict[str, bool]:
    lowered = normalise(text)
    opt_out = False
    for sentence in re.split(r"[.!?;।]", lowered):
        for clause in sentence.split(","):
            if _matches(OPT_OUT, clause) and (_FOR_GOOD.search(clause) or not _TIMING.search(sentence)):
                opt_out = True
    gas = _matches(GAS, lowered) and not is_refrigerant(text)
    return {"urgent": gas or _matches(HAZARD, lowered), "opt_out": opt_out, "gas": gas}


def is_refrigerant(text: str) -> bool:
    """Cooling gas in an AC or fridge, with no smell and no sign of cooking gas."""
    lowered = normalise(text)
    return bool(re.search(r"\bgas\b|गैस", lowered) and _COOLING.search(lowered)
                and not _NOT_REFRIGERANT.search(lowered) and not _matches(HAZARD, lowered))
