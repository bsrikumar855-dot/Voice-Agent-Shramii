"""Listening and speaking, through Sarvam. The voice never decides anything: it only turns sound into the text a customer
could have typed, and the agent's text into sound. No recording is ever saved."""

import array
import base64
import io
import math
import re
import wave

from shramii import config, rag, replies, words
from shramii.decision import asks_time

LISTEN_MODEL, SPEAK_MODEL = "saaras:v4", "bulbul:v3"
SPEAKER = "shubh"  # a man's voice, because the Hindi replies say "bol raha hoon"
CODES = {"en": "en-IN", "hi": "hi-IN", "ta": "ta-IN"}
KEYTERMS = ["fridge", "geyser", "microwave", "washing machine"]
RATE = 24000  # every clip, so that two can be joined
LONGEST = 30  # seconds; Sarvam takes less than this in one request
SILENT = 30  # loudest moment out of 32767. A muted microphone gives 0, and quiet speech about 200
ATTEMPTS = 2
OPTIONS = {"timeout_in_seconds": 12, "max_retries": 0}  # our code owns the retry

MENU_KEYS = {"1": "1", "one": "1", "एक": "1", "ஒண்ணு": "1", "2": "2", "two": "2", "दो": "2", "ரெண்டு": "2",
             "3": "3", "three": "3", "तीन": "3", "மூணு": "3"}
_PAUSE = b"\0\0" * (RATE // 4)
_cache: dict[tuple[str, str, str], bytes] = {}


class TooLong(ValueError):
    pass


def _client():
    from sarvamai import SarvamAI

    return SarvamAI(api_subscription_key=config.require("SARVAM_API_KEY"))


def _twice(call):
    """One retry, but not when Sarvam says the request, the key or the credit is the problem."""
    for attempt in range(1, ATTEMPTS + 1):
        try:
            return call()
        except Exception as error:
            if attempt == ATTEMPTS or getattr(error, "status_code", None) in (400, 402, 403, 422):
                raise


# Listening

def _length_and_loudness(wav: bytes) -> tuple[float, float]:
    """Seconds, and the loudest twentieth of a second."""
    with wave.open(io.BytesIO(wav)) as sound:
        rate, step = sound.getframerate(), sound.getframerate() * sound.getnchannels() // 20
        seconds = sound.getnframes() / rate
        samples = array.array("h", sound.readframes(sound.getnframes()) if sound.getsampwidth() == 2 else b"")
    return seconds, max((math.sqrt(sum(x * x for x in samples[i:i + step]) / step)
                         for i in range(0, len(samples) - step + 1, step)), default=0)


def listen(wav: bytes) -> str:
    """What was said, or "" when nothing was understood. Raises TooLong for a recording of 30 seconds or more.

    Sarvam finds the language itself, because a customer may change it. When it names one that we do not speak (a short
    "हाँ" has come back in Odia), nothing was understood. Telling it the language instead turned "Huh?" into "हाँ".
    """
    seconds, loudness = _length_and_loudness(wav)
    if seconds >= LONGEST:
        raise TooLong(f"{seconds:.0f} seconds")
    if loudness < SILENT:
        return ""  # Seen live: from pure silence Sarvam wrote a whole sentence about a cooker
    client = _client()
    answer = _twice(lambda: client.speech_to_text.transcribe(
        file=("speech.wav", wav, "audio/wav"), model=LISTEN_MODEL, mode="transcribe", language_code="unknown",
        keyterms=KEYTERMS, request_options=OPTIONS))
    heard = answer.transcript.strip()
    if answer.language_code not in (None, *CODES.values()) or not re.search(r"\w", heard):
        return ""
    return heard


def as_typed(heard: str, pending: str | None, check: dict | None) -> tuple[str, str]:
    """(kind, value) for the same path that typed text takes.

    Sarvam writes a spoken "one" as "1.". At the menu that is key 1. After "2 to 4 or 4 to 6?" it is an hour, as when
    typed. Anywhere else it stays words, because nobody pressed anything.
    """
    bare = heard.strip().strip(".।!,?").strip().lower()
    if pending == "menu" and bare in MENU_KEYS:
        return "key", MENU_KEYS[bare]
    if re.fullmatch(r"[0-9]", bare):
        return "text", bare if asks_time(pending, check) else f"{bare}."
    return "text", heard


SAY_CANCEL = {
    "en": "To be sure, please say the word cancel, or say no to keep your visit.",
    "hi": "पक्का करने के लिए 'कैंसिल' बोलिए, या विज़िट रखने के लिए 'नहीं' बोलिए।",
    "ta": "உறுதி பண்ணிக்க 'கேன்சல்'னு சொல்லுங்க, இல்ல விசிட் வேணும்னா 'வேண்டாம்'னு சொல்லுங்க.",
}


def needs_the_word(heard: str, pending: str | None, check: dict | None) -> bool:
    """A bare yes is not enough to cancel by voice: Sarvam wrote a spoken "Huh?" as "हाँ" about 4 times in 10.

    This can only make the agent more careful. It never lets anything through that typed text would not.
    """
    may_cancel = pending == "release" or (pending == "check" and (check or {}).get("change") in ("cancel", "release"))
    return may_cancel and words.is_only_yes(heard) and not words.is_only_cancel(heard)


# Speaking

def _frames(wav: bytes) -> bytes:
    with wave.open(io.BytesIO(wav)) as sound:
        if (sound.getnchannels(), sound.getsampwidth(), sound.getframerate()) != (1, 2, RATE):
            raise ValueError("a clip came back in another format")
        return sound.readframes(sound.getnframes())


def join(clips: list[bytes]) -> bytes:
    """One clip with a short pause between the parts, so they can never play over each other."""
    out = io.BytesIO()
    with wave.open(out, "wb") as sound:
        sound.setnchannels(1)
        sound.setsampwidth(2)
        sound.setframerate(RATE)
        sound.writeframes(_PAUSE.join(_frames(clip) for clip in clips))
    return out.getvalue()


def speak(text: str, language: str, speaker: str = SPEAKER) -> bytes:
    """One sentence or more in one language ("en", "hi" or "ta"), as WAV."""
    key = (text, language, speaker)
    if key not in _cache:
        client = _client()
        made = _twice(lambda: client.text_to_speech.convert(
            text=text, language_code=CODES[language], speaker=speaker, model=SPEAK_MODEL, speech_sample_rate=RATE,
            output_audio_codec="wav", request_options=OPTIONS))
        if len(_cache) > 200:
            _cache.clear()
        _cache[key] = join([base64.b64decode(part) for part in made.audios])
    return _cache[key]


def say_aloud(parts: list[tuple[str, str]]) -> bytes:
    return join([speak(text, language) for text, language in parts])


def _split_menu(text: str, language: str) -> list[tuple[str, str]]:
    """The brief's menu sentence is English for everyone, so it gets an English voice."""
    before, menu, after = text.partition(replies.MENU)
    parts = [(before.strip(), language), (menu, "en"), (after.strip(), language)]
    return [(words, code) for words, code in parts if words]


def reply_parts(outcome: dict) -> list[tuple[str, str]]:
    """What to say for a saved outcome, as (text, language). Hinglish on the screen is said from its Hindi version."""
    shown = outcome["reply"]
    language = next((name for name in ("en", "hinglish", "hi", "ta", replies.BOTH) if replies.say(outcome, name) == shown), None)
    if language in ("hinglish", replies.BOTH):
        answer = (outcome.get("faq") or {}).get("choice")
        entry = next((e for e in rag.load_entries() if e["id"] == answer), None) if outcome.get("faq_answer") else None
        in_hindi = replies.say({**outcome, "faq_answer": entry["hi"] if entry else None}, "hi")
        english = _split_menu(replies.say(outcome, "en"), "en") if language == replies.BOTH else []
        return english + _split_menu(in_hindi, "hi")
    return _split_menu(shown, language or script_of(shown))


def opening_parts(opening: str) -> list[tuple[str, str]]:
    """The same for the greeting, which is not an outcome."""
    for window in replies.SPOKEN["hinglish"]:
        if opening == replies.opening(window, "hinglish"):
            return _split_menu(replies.opening(window, "hi"), "hi")
    return _split_menu(opening, script_of(opening))


def script_of(text: str) -> str:
    return "hi" if re.search(r"[\u0900-\u097f]", text) else "ta" if re.search(r"[\u0b80-\u0bff]", text) else "en"
