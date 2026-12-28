"""Voice, with a stand-in for Sarvam: no key, no network and no microphone."""

import array
import base64
import io
import math
import wave

import pytest
from conftest import reply
from test_app import app, call, click, drawn, go, spoken
from test_cases import rows, said, tickets, where

from shramii import config, replies, voice, voice_desk


def tone(seconds=1.0, loudness=5000, rate=16000) -> bytes:
    out = io.BytesIO()
    with wave.open(out, "wb") as sound:
        sound.setnchannels(1)
        sound.setsampwidth(2)
        sound.setframerate(rate)
        sound.writeframes(array.array("h", (int(loudness * math.sin(i / 5)) for i in range(int(seconds * rate)))).tobytes())
    return out.getvalue()


class Sarvam:
    """Hears the next line it was given, and speaks one second for every sentence."""

    def __init__(self, *lines):
        self.lines, self.listened, self.said, self.trouble = list(lines), [], [], []
        self.speech_to_text = self.text_to_speech = self

    def transcribe(self, **request):
        self.listened.append(request)
        line = self.lines.pop(0)
        if isinstance(line, Exception):
            raise line
        text, language = line if isinstance(line, tuple) else (line, "en-IN")
        return type("Heard", (), {"transcript": text, "language_code": language})

    def convert(self, **request):
        self.said.append((request["text"], request["language_code"], request["speaker"]))
        if self.trouble:
            raise self.trouble.pop(0)
        clip = tone(1, rate=request["speech_sample_rate"])
        return type("Made", (), {"audios": [base64.b64encode(clip).decode()]})


@pytest.fixture
def sarvam(monkeypatch):
    voice._cache.clear()

    def hears(*lines):
        stand_in = Sarvam(*lines)
        monkeypatch.setenv("SARVAM_API_KEY", "stand-in")
        monkeypatch.setattr("sarvamai.SarvamAI", lambda api_subscription_key: stand_in)
        return stand_in

    return hears


def record(page, wav=None):
    """Press the microphone, speak and stop."""
    page.audio_input[0].set_value(("speech.wav", wav or tone(), "audio/wav"))
    page = page.run()
    assert not page.exception
    return page


def with_voice(page):
    page.toggle(key="voice").set_value(True).run()
    return page


def events():
    return [(r["kind"], r["value"]) for r in rows("SELECT kind, value FROM call_responses ORDER BY received_at, event_id")]


def players(page):
    return page.get("audio")


# Listening

def test_the_request_to_listen(sarvam):
    heard = sarvam(" Fridge is not cooling. ")
    assert voice.listen(tone()) == "Fridge is not cooling."
    request = heard.listened[0]
    assert (request["model"], request["mode"], request["language_code"]) == ("saaras:v4", "transcribe", "unknown")
    assert request["keyterms"] == ["fridge", "geyser", "microwave", "washing machine"]


def test_a_language_we_do_not_speak_counts_as_not_heard(app, sarvam):
    """Seen live: a plain "हाँ" was written in Odia. Listening again as Hindi also turned "Ah" and "Huh?" into "हाँ",
    which could cancel a visit nobody agreed to cancel. So the customer is asked to say it again."""
    stand_in = sarvam(("ହଁ।", "od-IN"), ("Huh.", "en-IN"))
    page = click(call(with_voice(app(said("unclear"))), "V02"), "2")
    page = record(page)
    assert [w.value for w in page.warning] == [voice_desk.NOT_HEARD] and len(stand_in.listened) == 1
    assert events() == [("key", "2")] and where("V02")[0] == "booked"
    page = record(page)
    assert events() == [("key", "2"), ("text", "Huh.")] and where("V02")[0] == "booked"


def test_silence_is_never_sent_because_sarvam_invents_words_for_it(sarvam):
    heard = sarvam()
    assert voice.listen(tone(loudness=0)) == "" and heard.listened == []


@pytest.mark.parametrize("seconds,long", [(29.9, False), (30, True), (45, True)])
def test_thirty_seconds_or_more_is_refused(sarvam, seconds, long):
    heard = sarvam("ok")
    if long:
        with pytest.raises(voice.TooLong):
            voice.listen(tone(seconds, rate=8000))
        assert heard.listened == []
    else:
        assert voice.listen(tone(seconds, rate=8000)) == "ok"


def test_listening_is_tried_twice_but_not_when_the_key_is_refused(sarvam):
    heard = sarvam(TimeoutError(), "yes")
    assert voice.listen(tone()) == "yes" and len(heard.listened) == 2
    refused = RuntimeError("no")
    refused.status_code = 403
    heard = sarvam(refused, "yes")
    with pytest.raises(RuntimeError):
        voice.listen(tone())
    assert len(heard.listened) == 1


@pytest.mark.parametrize("heard", ["1.", "1।", "One.", "एक।", "ஒண்ணு."])
def test_a_spoken_one_is_the_key_only_at_the_menu(heard):
    assert voice.as_typed(heard, "menu", None) == ("key", "1")
    for later in ("details", "landmark", "anything_else", "cancel_check"):
        kind, value = voice.as_typed(heard, later, None)
        assert kind == "text" and value not in ("1", "2", "3")


@pytest.mark.parametrize("heard,key", [("2.", "2"), ("two", "2"), ("दो", "2"), ("ரெண்டு", "2"), ("3।", "3"), ("three", "3"),
                                       ("तीन", "3"), ("மூணு", "3")])
def test_two_and_three_at_the_menu(heard, key):
    assert voice.as_typed(heard, "menu", None) == ("key", key)


def test_a_number_after_a_time_question_is_an_hour_as_when_typed():
    assert voice.as_typed("2.", "time_choice", None) == ("text", "2")
    assert voice.as_typed("4।", "check", {"change": "time"}) == ("text", "4")


# Speaking

def outcome(say, language, **more):
    made = {"say": say, "window_now": "09:00", "offered": [], **more}
    return {**made, "reply": replies.say(made, language)}


@pytest.mark.parametrize("language,code", [("en", "en"), ("hinglish", "hi"), ("hi", "hi"), ("ta", "ta")])
def test_each_reply_is_spoken_in_its_language_and_hinglish_from_hindi(language, code):
    parts = voice.reply_parts(outcome(["confirmed", "anything_else"], language))
    assert [c for _, c in parts] == [code]
    assert parts[0][0] == replies.say(outcome(["confirmed", "anything_else"], code), code)


def test_the_menu_sentence_is_always_spoken_in_english():
    for language in ("hinglish", "hi", "ta"):
        parts = voice.opening_parts(replies.opening("09:00", language))
        assert [c for _, c in parts] == ["ta" if language == "ta" else "hi", "en"] and parts[1][0] == replies.MENU
    assert voice.reply_parts(outcome(["wrong_key", "menu"], "hinglish"))[-1] == (replies.MENU, "en")


def test_an_faq_answer_in_hinglish_is_spoken_from_its_hindi_text():
    parts = voice.reply_parts(outcome(["faq_answer", "anything_else"], "hinglish", faq={"choice": "visit_fee"},
                                      faq_answer="Inspection visit ka charge Rs 299 hai. Repair ismein shamil nahi hai."))
    assert [c for _, c in parts] == ["hi"] and "299 रुपये" in parts[0][0] and "Inspection" not in parts[0][0]


def test_a_reply_in_two_languages_becomes_one_clip(sarvam):
    speaker = sarvam()
    parts = voice.reply_parts(outcome(["urgent"], replies.BOTH))
    clip = voice.say_aloud(parts)
    assert [c for _, c, _ in speaker.said] == ["en-IN", "hi-IN"] and {s for _, _, s in speaker.said} == {"shubh"}
    with wave.open(io.BytesIO(clip)) as sound:
        assert sound.getframerate() == voice.RATE and sound.getnframes() == int(2.25 * voice.RATE)  # 1 s, a pause, 1 s


def test_clips_with_different_rates_are_never_joined():
    with pytest.raises(ValueError):
        voice.join([tone(rate=voice.RATE), tone(rate=16000)])


def test_the_same_sentence_is_made_once(sarvam):
    speaker = sarvam()
    assert voice.speak("Yes", "en") == voice.speak("Yes", "en") and len(speaker.said) == 1


# In the call simulator

def test_voice_is_off_by_default_and_then_nothing_is_asked_of_sarvam(app, sarvam):
    stand_in = sarvam()
    page = click(call(app(), "V02"), "7")
    assert page.toggle(key="voice").value is False and not page.audio_input and not players(page)
    assert stand_in.said == [] and stand_in.listened == []


def test_a_normal_spoken_turn(app, sarvam):
    stand_in = sarvam("1.", "Fridge is not cooling.")
    page = call(with_voice(app(said("give_details", appliance="fridge", problem="not cooling", language="en"))), "V02")
    assert players(page)[0].proto.autoplay and stand_in.said[0][0].startswith("Hello!")
    page = record(page)
    page = record(page)
    assert events() == [("key", "1"), ("text", "Fridge is not cooling.")]
    assert "Fridge is not cooling." in spoken(page) and "landmark" in spoken(page)[-1]
    assert stand_in.said[-1][0] == spoken(page)[-1] and players(page)[0].proto.autoplay


def test_the_reply_plays_once_and_not_after_a_refresh_or_another_button(app, sarvam):
    sarvam()
    page = click(call(with_voice(app()), "V02"), "7")
    assert players(page)[0].proto.autoplay
    page = page.run()
    assert not players(page)[0].proto.autoplay
    page = go(go(page, "Schedule"), "Call simulator")
    assert not players(page)[0].proto.autoplay and page.toggle(key="voice").value is True


def test_the_same_recording_is_never_sent_twice(app, sarvam):
    stand_in = sarvam("1.")
    page = record(call(with_voice(app()), "V02"))
    first = page.audio_input[0]
    page = page.run().run()
    assert events() == [("key", "1")] and len(stand_in.listened) == 1 and first.value is None


@pytest.mark.parametrize("line,wav,note", [
    ("", None, voice_desk.NOT_HEARD), ("...", None, voice_desk.NOT_HEARD), (None, tone(loudness=0), voice_desk.NOT_HEARD),
    (None, tone(31, rate=8000), voice_desk.TOO_LONG)])
def test_nothing_understood_uses_no_turn_and_saves_nothing(app, sarvam, line, wav, note):
    sarvam(*([line] if line is not None else []))
    page = record(call(with_voice(app()), "V02"), wav)
    assert [w.value for w in page.warning] == [note] and events() == []
    page = click(page, "7")  # the call goes on
    assert events() == [("key", "7")] and not page.warning


def test_a_listening_error_leaves_the_call_open(app, sarvam):
    sarvam(TimeoutError(), TimeoutError(), "1.")
    page = record(call(with_voice(app()), "V02"))
    assert [w.value for w in page.warning] == [voice_desk.NOT_LISTENED] and events() == []
    page = record(page)
    assert events() == [("key", "1")]


def test_a_speaking_error_leaves_the_words_on_the_screen(app, sarvam):
    stand_in = sarvam()
    page = call(with_voice(app()), "V02")
    stand_in.trouble = [TimeoutError(), TimeoutError()]
    page = click(page, "7")
    assert any(c.value == voice_desk.NOT_SPOKEN for c in page.caption) and not players(page)
    assert "that is not an option" in spoken(page)[-1] and where("V02")[0] == "booked"


def test_without_a_key_the_call_goes_on_in_text(app):
    voice._cache.clear()
    with pytest.raises(config.MissingSetting):
        voice.listen(tone())
    page = record(call(with_voice(app()), "V02"))
    assert [w.value for w in page.warning] == [voice_desk.NOT_LISTENED]
    page = click(click(page, "7"), "7")
    assert where("V02")[0] == "held" and len(tickets("V02")) == 1


@pytest.mark.parametrize("chosen,greeting", [("saved", "Hello!"), ("en", "Hello!"), ("hi", "Namaste!"), ("ta", "வணக்கம்!")])
def test_the_customer_s_language_can_be_chosen(app, sarvam, chosen, greeting):
    stand_in = sarvam()
    page = with_voice(app())
    page.selectbox(key="language").select(chosen).run()
    page = call(page, "V02")
    assert spoken(page)[0].startswith(greeting) and spoken(page)[0].endswith(replies.MENU)
    assert stand_in.said[0][1] == {"hi": "hi-IN", "ta": "ta-IN"}.get(chosen, "en-IN")


def test_a_call_starts_in_english_unless_another_language_is_chosen(app):
    """The user's own call: V01 is saved as Hindi, and the greeting came in Hinglish."""
    page = app()
    assert page.selectbox(key="language").value == "en"
    assert spoken(call(page, "V01"))[0].startswith("Hello! This is the automated assistant")
    page.selectbox(key="language").select("saved").run()
    assert spoken(call(page, "V08"))[0].startswith("Namaste!")  # "As saved" still follows the customer's record


def test_a_danger_said_aloud_reaches_the_safety_rules(app, sarvam):
    sarvam("கருகுற வாசனை வருது.")
    page = record(call(with_voice(app()), "V06"))
    assert where("V06")[0] == "held" and tickets("V06")[0]["priority"] == "urgent" and "chosen" in drawn(page)


def test_scripted_runs_never_touch_voice(demo_day, sarvam):
    from conftest import ScriptedModel

    from shramii import runner

    stand_in = sarvam()
    runner.run_call("V01", model=ScriptedModel(reply()))
    assert stand_in.said == [] and stand_in.listened == []


def test_a_reply_that_was_interrupted_is_spoken_when_the_page_is_drawn_again(app, sarvam):
    """Seen in a browser: changing section while the sound was being made left "The voice did not work" on the page."""
    from streamlit.runtime.scriptrunner_utils.exceptions import StopException

    stand_in = sarvam()
    page = call(with_voice(app()), "V02")
    stand_in.trouble = [StopException()]  # what Streamlit does to a run when another button is pressed
    page = click(page, "7")
    page = page.run()
    assert stand_in.trouble == [] and players(page)[0].proto.autoplay
    assert not any(c.value == voice_desk.NOT_SPOKEN for c in page.caption)


# A spoken "Huh?" can be written down as "हाँ", so by voice a bare yes never cancels

@pytest.mark.parametrize("yes,language,asked", [
    ("Ha.", "hi-IN", "कैंसिल"), ("हाँ", "hi-IN", "कैंसिल"), ("ஆமாங்க.", "ta-IN", "கேன்சல்"), ("Yes.", "en-IN", "cancel")])
def test_a_spoken_yes_alone_does_not_cancel(app, sarvam, yes, language, asked):
    start = {"hi-IN": "मुझे विज़िट कैंसिल करनी है।", "ta-IN": "எனக்கு விசிட் கேன்சல் பண்ணணும்.", "en-IN": "I want to cancel my visit."}[language]
    word = {"hi-IN": "कैंसिल।", "ta-IN": "கேன்சல்.", "en-IN": "Cancel."}[language]
    code = language[:2]
    page = app(said("cancel", language=code), said("cancel", language=code))
    stand_in = sarvam((start, language), (yes, language), (word, language))
    page.session_state["voice"] = True
    page = record(call(page, "V04"))
    turns = rows("SELECT count(*) AS n FROM call_responses")[0]["n"]
    page = record(page)
    assert where("V04") == ("booked", "Asha", "11:00") and tickets("V04") == []
    assert rows("SELECT count(*) AS n FROM call_responses")[0]["n"] == turns  # no turn was used
    assert asked in page.session_state["voice_note"] and asked in stand_in.said[-1][0]
    record(page)
    assert where("V04")[0] == "cancelled"


def test_a_typed_yes_still_cancels(app, sarvam):
    page = app(said("cancel"), said("confirm"))
    sarvam()
    page.session_state["voice"] = True
    from test_app import say
    page = say(call(page, "V04"), "I want to cancel my visit")
    say(page, "haan")
    assert where("V04")[0] == "cancelled"


@pytest.mark.parametrize("pending,check,careful", [
    ("check", {"change": "cancel"}, True), ("check", {"change": "release"}, True), ("release", None, True),
    ("check", {"change": "time"}, False), ("check", {"change": "keep"}, False), ("time_choice", None, False), ("landmark", None, False)])
def test_only_questions_that_can_cancel_need_the_word(pending, check, careful):
    assert voice.needs_the_word("हाँ", pending, check) is careful
    assert not voice.needs_the_word("हाँ, कैंसिल कर दो।", pending, check) and not voice.needs_the_word("नहीं।", pending, check)
