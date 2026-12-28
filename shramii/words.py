"""What the customer's own words say, read by code. The model's reading is checked against this.

Pure functions. When these disagree with the model, decision.py asks one yes/no question
instead of moving, cancelling or releasing a visit.
"""

import re

from shramii.guardrails import normalise
from shramii.tamil import is_tamil

UNKNOWN = "unknown"  # an hour we never visit at, such as 7

_HOURS = {
    "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9,
    "ten": 10, "eleven": 11, "twelve": 12,
    "ek": 1, "do": 2, "teen": 3, "char": 4, "chaar": 4, "paanch": 5, "panch": 5, "chhe": 6, "saat": 7,
    "aath": 8, "nau": 9, "das": 10, "gyarah": 11, "gyaarah": 11, "barah": 12, "baarah": 12,
    "एक": 1, "दो": 2, "तीन": 3, "चार": 4, "पांच": 5, "पाँच": 5, "छह": 6, "सात": 7, "आठ": 8, "नौ": 9,
    "दस": 10, "ग्यारह": 11, "बारह": 12,
}
_AMBIGUOUS = {"one", "ek", "do", "एक", "दो"}  # "kar do" is not two o'clock
_MARKER = {"baje", "bje", "bajey", "बजे", "o'clock", "oclock", "am", "pm"}
_BEFORE_TIME = {"at", "by", "subah", "dopahar", "shaam", "morning", "afternoon", "evening", "सुबह", "दोपहर", "शाम"}
_PART_OF_DAY = {
    "am": "morning", "subah": "morning", "morning": "morning", "सुबह": "morning",
    "pm": "evening", "dopahar": "afternoon", "afternoon": "afternoon", "दोपहर": "afternoon",
    "shaam": "evening", "evening": "evening", "शाम": "evening", "raat": "night", "night": "night", "रात": "night",
}
_BEFORE_TIME |= {"raat", "night", "रात"}
_JOINING = {"ko", "ke", "at", "in", "the", "को", "के"}  # "raat ko 9", "9 in the morning"
_RANGE = {"to", "se", "till", "-", "से"}
_NOT_A_TIME_AFTER = {
    "din", "day", "days", "saal", "sal", "year", "years", "mahine", "month", "months", "hafte", "week", "weeks",
    "ghante", "hour", "hours", "baar", "times", "ton", "star", "litre", "liter", "kg", "log", "people", "kamre",
    "rooms", "ac", "fridge", "machine", "number", "th", "st", "nd", "rd", "दिन", "साल", "महीने", "हफ्ते", "घंटे", "बार", "लोग", "एसी",
}
_NOT_A_TIME_BEFORE = {"number", "no", "house", "flat", "gali", "sector", "block", "floor", "room", "plot", "नंबर",
                      "गली", "सेक्टर", "rs", "₹"}
# After an hour, these turn it down: "4 baje nahi chalega", "4 baje main busy hoon", "4 is too late".
_HINDI_NO = {"nahi", "nahin", "mat", "na", "mushkil", "dikkat", "problem", "busy", "late", "too", "मुश्किल", "दिक्कत", "नहीं", "मत", "ना", "न"}
_ENGLISH_NO = {"not", "don't", "dont", "won't", "can't", "cannot", "no", "never"}

_TOKEN = re.compile(r"\d+(?:[.:]\d+)?|[\w'\u0900-\u097f]+|-")
_DIGITS = str.maketrans("०१२३४५६७८९", "0123456789")


def _hour(token: str) -> int | None:
    if token in _HOURS:
        return _HOURS[token]
    if re.fullmatch(r"\d{1,2}([:.]\d\d)?", token):
        hour = int(re.split("[:.]", token)[0])
        return hour if 1 <= hour <= 18 else None
    return None


def _working_hour(hour: int, part: str | None) -> int:
    """The hour, or 0 when the part of the day puts it outside working hours: "raat 9", "subah 4"."""
    if part == "night" or (part == "morning" and not 9 <= hour <= 11):
        return 0
    if part in ("afternoon", "evening") and 7 <= hour <= (11 if part == "evening" else 10):
        return 0  # "shaam 9" is 21:00
    return hour


def window_for(hour: int) -> str:
    """The visit window that contains this hour. 1 to 6 are afternoon hours."""
    if hour in (9, 10):
        return "09:00"
    if hour in (11, 12, 1, 13):
        return "11:00"
    if hour in (2, 3, 14, 15):
        return "14:00"
    if hour in (4, 5, 16, 17):
        return "16:00"
    return UNKNOWN


def _read_clause(tokens: list[str]) -> list[tuple[bool, str, bool]]:
    """(marked as a time, window, refused) for each number that could be an hour."""
    found, skip = [], -1
    joins = _RANGE | ({"and", "aur", "और"} if {"between", "beech", "बीच"} & set(tokens) else set())

    def at(index: int) -> str:
        return tokens[index] if 0 <= index < len(tokens) else ""

    def part_of_day(i: int) -> str | None:
        """The part of the day said right before or right after this hour."""
        before = i - 1
        while at(before) in _JOINING:
            before -= 1
        after = i + 1
        while at(after) in _JOINING or (at(after) in _MARKER and at(after) not in _PART_OF_DAY):
            after += 1
        if at(after) in ("am", "pm"):  # the most exact, so it wins
            return _PART_OF_DAY[at(after)]
        return _PART_OF_DAY.get(at(before)) or _PART_OF_DAY.get(at(after))

    for i, token in enumerate(tokens):
        hour = _hour(token)
        if hour is None or i <= skip:
            continue
        part = part_of_day(i)
        marker = at(i + 1) in _MARKER
        j = i + 2 if marker else i + 1
        is_range = at(j) in joins and _hour(at(j + 1)) is not None
        if is_range:  # "2 to 4": the start is what matters
            skip = j + 1
            marker = marker or at(j + 2) in _MARKER or token not in _AMBIGUOUS
        elif marker and at(j) in ("se", "से"):
            continue  # "2 baje se band hai", "4 baje se pehle": not a time to come
        if not marker and (token in _AMBIGUOUS or at(i + 1) in _NOT_A_TIME_AFTER or at(i - 1) in _NOT_A_TIME_BEFORE):
            continue
        following = []
        for later in tokens[i + 1:i + 6]:  # stop at the next hour: "9 baje nahi 2 baje aana"
            if _hour(later) is not None and later not in _AMBIGUOUS:
                break
            following.append(later)
        refused = any(t in _HINDI_NO for t in following) or any(
            t in _ENGLISH_NO for t in tokens[max(0, i - 3):i])
        found.append((marker or part is not None or ":" in token or at(i - 1) in _BEFORE_TIME,
                      window_for(_working_hour(hour, part)), refused))
    return found


def read_times(text: str, bare: bool = True) -> tuple[set[str], set[str]]:
    """The windows the customer named, and the ones they refused ("4 baje nahi chalega").

    bare=False ignores numbers with no time marker, such as "flat no 4, near 2 temples".
    """
    plain = normalise(text).translate(_DIGITS)
    found = [item for clause in re.split(r"[,;!?।]|\.(?!\d)", plain) for item in _read_clause(_TOKEN.findall(clause))]
    if not bare or any(marked for marked, _, _ in found):
        found = [item for item in found if item[0]]  # "2 AC, 4 baje": only the marked one is a time
    refused = {window for _, window, no in found if no}
    return {window for _, window, no in found if not no} - refused, refused


def _clauses(text: str) -> list[str]:
    return [c.strip() for c in re.split(r"[,.;!?।]|\b(?:but|lekin|magar|balki)\b", normalise(text)) if c.strip()]


_PLAIN_NO = re.compile(r"^(ji |जी )?(no|nope|nahi|nahin|na|नहीं|ना)( (no|nahi|nahin|नहीं))*( (thanks|thank you|ji|sir|madam|bhai|जी))?$")
_WONT_WORK = re.compile(r"nahi (chalega|chalegi|ho (payega|paayega|sakta|sakega))|(won't|will not|doesn't|does not|can't) "
                        r"(work|do|suit)|not (possible|convenient|suitable)|mushkil|difficult|नहीं (चलेगा|चलेगी|हो पाएगा|हो सकता)|मुश्किल")
_YES = re.compile(r"\b(haan|haa|ha|han|haanji|yes|yeah|yep|yup|ok|okay|sure|ji|bilkul|theek|thik|sahi|correct|"
                  r"fine|works|done|perfect|great|chalega|chalegi|ho jayega|go ahead|(kar|chhod|rakh|bhej) (do|dijiye|dijiyega|den))\b|हाँ|हां|जी|ठीक|सही|चलेगा|कर (दो|दीजिए)|छोड़? दो|छोड दो")
# The only words allowed in a plain yes, besides "cancel it". "Haan? Kya bola?" and "hello ji" are not a yes.
_YES_WORDS = set(normalise("""
    haan haa ha han haanji yes yeah yep yup ok okay sure ji bilkul theek thik sahi correct fine done perfect great
    chalega chalegi hai he woh wo yeh ye hi kar karo kardo do de dijiye dijiyega chhod chhodo chod please it that
    this is i am absolutely of course release bhai sir madam thanks thank you dhanyavaad
    हाँ हां जी ठीक सही है चलेगा कर दो दीजिए छोड़ छोड वह वो यह बिल्कुल धन्यवाद
""").split())
# These agree to a time, but never to cancelling: "haan visit rakho" means keep it.
_KEEP_WORDS = _YES_WORDS | set(normalise("""
    rakh rakho rakhiye lo confirm chahiye kal ka ko slot visit रख रखो रखिए चाहिए कल का को
""").split())
# With "cancel", these also make a plain request: "main visit cancel karna chahta hoon".
_REQUEST_WORDS = _YES_WORDS | set(normalise("""
    i want to my the just mujhe main meri mera apni karna karni karwana dena chahta chahti hoon hun hu
    kal ka ko slot visit कल का को
    मुझे मैं मेरी मेरा अपनी करना करनी करवाना देना चाहता चाहती हूँ हूं विज़िट
""").split())
_WORD = re.compile(r"[\w'\u0900-\u097f]+")
_ANY_NO = re.compile(r"\b(nahi|nahin|mat|no|not|don'?t|never)\b|नहीं|मत")
_CANCEL = r"(cancel\w*|कैंसल|कैन्सल|कैंसिल|रद्द)"
_CANCEL_NO = re.compile(rf"{_CANCEL}\s+(\S+\s+){{0,4}}(mat|na|nahi|nahin|not|मत|न|ना|नहीं)(\s|$)"
                        rf"|(mat|don'?t|do not|never|not|no need|without|मत|नहीं)\s+(\S+\s+){{0,3}}{_CANCEL}")
_MISTAKE = re.compile(r"\b(galti|galati|ghalti|by mistake|(wrong|galat) (button|key|number)|dab gaya|dab gayi|"
                      r"ruk(o|iye|iyega|na|jao)|wait|hold on|hang on)\b|गलती|गलत बटन|रुक|दब ग")
_AWAY = re.compile(r"\b(not (be )?(at )?home|(won't|will not|can't) be (at )?(home|there|in)|be away|out of (town|station)|"
                   r"ghar (pe|par|mein|me) nahi|nahi (rahunga|rahungi|rahenge|honge|hounga|milunga)|"
                   r"bahar (hoon|hu|hun|ja\w*|rahunga|rahungi|honge))\b|घर (पर|पे|में) नहीं|नहीं (रहूंगा|रहूंगी|रहेंगे)|बाहर")
_KEEP = re.compile(r"\b(keep|rakh\w*|kal hi|same|wahi|rehne)\b|रख|कल ही|वही|रहने")


def is_plain_no(text: str) -> bool:
    """A short "no" or "that won't work", not a sentence that merely contains "nahi"."""
    return any(_PLAIN_NO.search(c) or _WONT_WORK.search(c) for c in _clauses(text))


# How people say they are done. "நன்றி" and "அவ்வளவுதான்" are Tamil for "thanks" and "that's all".
_DONE = re.compile(
    r"(bas|bas itna hi|itna hi|(aur )?kuch nahi|that'?s (all|it)|that is (all|it)|nothing( else| more)?|bye|"
    r"thanks|thank you|dhanyavaad|shukriya|बस|(बस )?इतना ही( है)?|(और )?कुछ नहीं|धन्यवाद|शुक्रिया|थैंक्स|थैंक यू|"
    r"அவ்வளவுதான்|அவ்வளவுதாங்க|(வேற )?(எதுவும்|ஒண்ணும்|ஒன்னும்|ஒன்றும்) nahi|நன்றி|நன்றிங்க|தேங்க்ஸ்|தேங்க் யூ)")


def is_only_no(text: str) -> bool:
    """Nothing but a "no" or "that's all", such as the answer to "Anything else?"."""
    clauses = _clauses(text)
    return bool(clauses) and all(_PLAIN_NO.search(c) or _DONE.fullmatch(c) for c in clauses)


def has_no(text: str) -> bool:
    return bool(_ANY_NO.search(normalise(text)))


def is_clear_yes(text: str) -> bool:
    return not is_plain_no(text) and any(_YES.search(c) and not _ANY_NO.search(c) for c in _clauses(text))


def is_only_yes(text: str, keeping: bool = False) -> bool:
    """A yes and nothing else. A yes word inside another sentence must not cancel a visit.

    keeping=True is for a question about a time, where "haan rakho" and "ok confirm" are also a yes.
    """
    said = normalise(text)
    return "?" not in said and is_clear_yes(text) and set(_WORD.findall(said)) <= (
        _KEEP_WORDS if keeping else _YES_WORDS)


def names_cancel(text: str) -> bool:
    return bool(re.search(_CANCEL, normalise(text)))


def refuses_cancel(text: str) -> bool:
    clauses = _clauses(text)
    if any(_CANCEL_NO.search(c) or (re.search(_CANCEL, c) and re.search(r"\b(why|kyun?|galat)\b|क्यों|गलत", c))
           for c in clauses):
        return True
    named = [i for i, c in enumerate(clauses) if re.search(_CANCEL, c)]
    return bool(named) and any(_PLAIN_NO.search(c) for c in clauses[named[-1] + 1:])  # "cancel? no"


def asks_to_cancel(text: str) -> bool:
    """A request to cancel, not a refusal, a question or an "if"."""
    if refuses_cancel(text):
        return False
    return any(re.search(_CANCEL, c) and not c.endswith("?") and not re.search(r"\b(if|agar)\b|अगर", c)
               for c in re.findall(r"[^,.;!?।]+[,.;!?।]?", normalise(text)))


def is_only_cancel(text: str) -> bool:
    """A request to cancel and nothing else. "Haan cancel kya hota hai" asks about it and must not do it."""
    said = normalise(text)
    return "?" not in said and asks_to_cancel(text) and all(
        word in _REQUEST_WORDS or re.fullmatch(_CANCEL, word) for word in _WORD.findall(said))


def is_mistake(text: str) -> bool:
    return bool(_MISTAKE.search(normalise(text)))


def says_away(text: str) -> bool:
    return bool(_AWAY.search(normalise(text)))


def wants_to_keep(text: str) -> bool:
    return bool(_KEEP.search(normalise(text))) and not asks_to_cancel(text)


def declines_release(text: str) -> bool:
    return is_plain_no(text) or refuses_cancel(text) or wants_to_keep(text)


def reply_language(text: str, model_language: str | None, current: str) -> str:
    """Devanagari is answered in Hindi and Tamil script in Tamil. Latin script never is."""
    if is_tamil(text):
        return "ta"
    if re.search(r"[\u0900-\u097f]", text):
        return "hi"
    if model_language:
        return "hinglish" if model_language == "hi" else model_language
    return "hinglish" if current == "hi" else current
