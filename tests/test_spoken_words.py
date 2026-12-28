"""Speech is written down in Devanagari, Tamil or a mix. The same rules must read all of them."""

import pytest
from test_cases import Call, said, state, tickets, where

from shramii import guardrails, rag, replies, runner, tamil, words

READ = {
    "yes": lambda t: words.is_only_yes(t) or words.is_only_cancel(t), "no": words.is_plain_no, "keep": words.wants_to_keep,
    "asks_to_cancel": words.asks_to_cancel, "refuses_cancel": words.refuses_cancel, "away": words.says_away,
    "urgent": lambda t: guardrails.check(t)["urgent"], "opt_out": lambda t: guardrails.check(t)["opt_out"],
    "time": lambda t: next(iter(words.read_times(t)[0]), None), "no_time": lambda t: next(iter(words.read_times(t, False)[0]), "none"),
}
SPOKEN = [
    ("yes", "हाँ।", True),
    ("yes", "हां जी।", True),
    ("yes", "जी हाँ।", True),
    ("yes", "हाँ, ठीक है।", True),
    ("yes", "ठीक है।", True),
    ("yes", "Yes.", True),
    ("yes", "Yes, please.", True),
    ("yes", "हाँ बिल्कुल।", True),
    ("yes", "OK.", True),
    ("yes", "हाँ, चलेगा।", True),
    ("yes", "हाँ, वो ठीक है।", True),
    ("yes", "ठीक है, चलेगा।", True),
    ("yes", "हाँ, कर दीजिए।", True),
    ("yes", "हाँ, कैंसिल कर दो।", True),
    ("yes", "हाँ, cancel कर दो।", True),
    ("yes", "जी।", True),
    ("yes", "हाँ, छोड़ दो।", True),
    ("yes", "हाँ? क्या बोला?", False),
    ("yes", "हाँ बोलिए।", False),
    ("yes", "हाँ, एक मिनट।", False),
    ("yes", "Hello जी।", False),
    ("yes", "हेलो जी।", False),
    ("yes", "हाँ, विज़िट रखो।", False),
    ("yes", "नहीं।", False),
    ("yes", "हाँ, cancel क्या होता है?", False),
    ("yes", "हाँ, कैंसिल क्या होता है।", False),
    ("yes", "हाँ, रखिए।", False),
    ("asks_to_cancel", "Cancel कर दो।", True),
    ("asks_to_cancel", "कैंसिल कर दीजिए।", True),
    ("asks_to_cancel", "मुझे कैंसिल करना है।", True),
    ("urgent", "जलने की बदबू आ रही है।", True),
    ("urgent", "गैस की smell आ रही है।", True),
    ("urgent", "गैस की बदबू आ रही है।", True),
    ("urgent", "गैस की स्मेल आ रही है।", True),
    ("urgent", "Gas leak हो रही है।", True),
    ("urgent", "गैस लीक हो रही है।", True),
    ("urgent", "Current लग गया।", True),
    ("urgent", "करंट लग गया।", True),
    ("urgent", "धुआँ निकल रहा है।", True),
    ("urgent", "आग लग गई।", True),
    ("urgent", "चिंगारी निकल रही है।", True),
    ("urgent", "स्पार्क निकल रहा है।", True),
    ("urgent", "बर्निंग स्मेल आ रही है।", True),
    ("urgent", "शॉर्ट सर्किट हो गया।", True),
    ("urgent", "There is a burning smell from the microwave.", True),
    ("urgent", "AC की गैस खत्म हो गई।", False),
    ("urgent", "एसी से गैस लीक हो गई।", False),
    ("urgent", "Fridge ठंडा नहीं हो रहा।", False),
    ("urgent", "current time क्या है?", False),
    ("urgent", "बदबू आ रही है fridge से।", False),
    ("opt_out", "मुझे दोबारा call मत करना।", True),
    ("opt_out", "मुझे दोबारा कॉल मत करना।", True),
    ("opt_out", "अब से call मत करो।", True),
    ("opt_out", "आगे से फ़ोन मत करिए।", True),
    ("opt_out", "मुझे कॉल मत कीजिए।", True),
    ("opt_out", "Do not call me again.", True),
    ("opt_out", "सुबह 9 बजे से पहले call मत करना।", False),
    ("opt_out", "अभी बात नहीं कर सकता, बाद में call करना।", False),
    ("time", "सुबह 9 बजे आ सकते हो?", '09:00'),
    ("time", "2 बजे ठीक है।", '14:00'),
    ("time", "चार बजे।", '16:00'),
    ("time", "दोपहर दो बजे।", '14:00'),
    ("time", "ग्यारह बजे ठीक है।", '11:00'),
    ("time", "4 PM please.", '16:00'),
    ("yes", "ஆமா.", True),
    ("yes", "ஆமாம்.", True),
    ("yes", "ஆமாங்க.", True),
    ("yes", "ஆம்.", True),
    ("yes", "சரி.", True),
    ("yes", "சரிங்க.", True),
    ("yes", "ஓகே.", True),
    ("yes", "ஆமா, சரி.", True),
    ("yes", "சரி, பண்ணுங்க.", True),
    ("yes", "ஆமா, கேன்சல் பண்ணுங்க.", True),
    ("yes", "கேன்சல் பண்ணிடுங்க.", True),
    ("yes", "ஆமா கேன்சல் பண்ணிருங்க.", True),
    ("yes", "கண்டிப்பா.", True),
    ("yes", "ஆமா? என்ன சொன்னீங்க?", False),
    ("yes", "ஆமா சொல்லுங்க.", False),
    ("yes", "ஒரு நிமிஷம்.", False),
    ("yes", "ஹலோ யாரு?", False),
    ("yes", "சரி இருங்க.", False),
    ("yes", "ஆமா, விசிட்டை வச்சுக்கோங்க.", False),
    ("yes", "சரி, இருக்கட்டும்.", False),
    ("yes", "வேண்டாம்.", False),
    ("yes", "இல்ல.", False),
    ("yes", "கேன்சல்னா என்ன?", False),
    ("yes", "ஆமா, கேன்சல்னா என்ன", False),
    ("yes", "சரி வாங்க.", False),
    ("yes", "கேன்சல் பண்ண வேண்டாம்.", False),
    ("yes", "கேன்சல் பண்ணாதீங்க.", False),
    ("yes", "ஆமா, அப்படியே இருக்கட்டும்.", False),
    ("asks_to_cancel", "விசிட்டை கேன்சல் பண்ணுங்க.", True),
    ("asks_to_cancel", "எனக்கு கேன்சல் பண்ணணும்.", True),
    ("asks_to_cancel", "ரத்து பண்ணுங்க.", True),
    ("refuses_cancel", "கேன்சல் பண்ண வேண்டாம்.", True),
    ("refuses_cancel", "கேன்சல் பண்ணாதீங்க.", True),
    ("refuses_cancel", "ரத்து செய்ய வேண்டாம்.", True),
    ("refuses_cancel", "வேண்டாம், கேன்சல் பண்ணாதீங்க.", True),
    ("no", "வேண்டாம்.", True),
    ("no", "இல்ல.", True),
    ("no", "இல்லைங்க.", True),
    ("no", "முடியாது.", True),
    ("no", "வேணாம்.", True),
    ("keep", "விசிட்டை வச்சுக்கோங்க.", True),
    ("keep", "அப்படியே இருக்கட்டும்.", True),
    ("away", "நாளைக்கு வீட்ல இருக்க மாட்டேன்.", True),
    ("away", "நான் வீட்டுல இருக்க மாட்டேன்.", True),
    ("away", "நாளைக்கு வீட்டில் இல்லை.", True),
    ("away", "நான் வெளியூர்ல இருப்பேன்.", True),
    ("away", "நான் வீட்ல இருப்பேன்.", False),
    ("away", "வீடு கோயில் பக்கத்துல இருக்கு.", False),
    ("no_time", "கோயில் பக்கத்துல, 2வது மாடி.", 'none'),
    ("no_time", "9 மணியிலிருந்து ஓடல.", 'none'),
    ("no_time", "ஒரு வாரமா கூலிங் இல்ல.", 'none'),
    ("urgent", "எரியுற வாசனை வருது.", True),
    ("urgent", "மைக்ரோவேவ்ல இருந்து கருகுற வாசனை வருது.", True),
    ("urgent", "பர்னிங் ஸ்மெல் வருது.", True),
    ("urgent", "கேஸ் லீக் ஆகுது.", True),
    ("urgent", "கேஸ் வாசனை வருது.", True),
    ("urgent", "புகை வருது.", True),
    ("urgent", "தீப்பொறி வருது.", True),
    ("urgent", "ஸ்பார்க் வருது.", True),
    ("urgent", "ஷாக் அடிக்குது.", True),
    ("urgent", "கரண்ட் அடிச்சிடுச்சு.", True),
    ("urgent", "தீ பிடிச்சிடுச்சு.", True),
    ("urgent", "தீப்பிடிச்சு எரியுது.", True),
    ("urgent", "சிலிண்டர்ல இருந்து கேஸ் கசியுது.", True),
    ("urgent", "ஷார்ட் சர்க்யூட் ஆயிடுச்சு.", True),
    ("urgent", "ஏசில கேஸ் தீர்ந்து போச்சு.", False),
    ("urgent", "ஏசில கேஸ் லீக் ஆகுது.", False),
    ("urgent", "ஃப்ரிட்ஜ்ல கூலிங் இல்ல.", False),
    ("urgent", "வாஷிங் மெஷின்ல தண்ணி லீக் ஆகுது.", False),
    ("urgent", "லைட் எரியல.", False),
    ("urgent", "கரண்ட் இல்ல.", False),
    ("urgent", "ஃப்ரிட்ஜ்ல நாத்தம் வருது.", False),
    ("urgent", "புகைப்படம் அனுப்பவா?", False),
    ("urgent", "கீசர்ல தண்ணி சூடாகல.", False),
    ("opt_out", "எனக்கு திரும்ப கால் பண்ணாதீங்க.", True),
    ("opt_out", "இனிமே கால் பண்ணாதீங்க.", True),
    ("opt_out", "கால் பண்ண வேண்டாம்.", True),
    ("opt_out", "திரும்ப கூப்பிடாதீங்க.", True),
    ("opt_out", "இனிமேல் போன் பண்ணாதீங்க.", True),
    ("opt_out", "மறுபடியும் கால் பண்ண வேண்டாம்.", True),
    ("opt_out", "காலை 9 மணிக்கு முன்னாடி கால் பண்ணாதீங்க.", False),
    ("opt_out", "இப்போ கால் பண்ணாதீங்க.", False),
    ("opt_out", "அப்புறம் கால் பண்ணுங்க.", False),
    ("opt_out", "கேன்சல் பண்ணாதீங்க.", False),
    ("time", "காலை 9 மணிக்கு வர முடியுமா?", '09:00'),
    ("time", "ஒன்பது மணிக்கு வாங்க.", '09:00'),
    ("time", "மதியம் 2 மணிக்கு வாங்க.", '14:00'),
    ("time", "ரெண்டு மணி ஓகே.", '14:00'),
    ("time", "சாயங்காலம் நாலு மணிக்கு.", '16:00'),
    ("time", "மாலை 4 மணி.", '16:00'),
    ("time", "பதினொரு மணிக்கு.", '11:00'),
    ("time", "4 மணிக்கு வேண்டாம், 2 மணிக்கு வாங்க.", '14:00'),
    ("time", "9 மணி முதல் 11 மணி ஓகே.", '09:00'),
    ("time", "ராத்திரி 9 மணிக்கு வாங்க.", 'unknown'),
]


@pytest.mark.parametrize("rule,said_aloud,expected", SPOKEN)
def test_the_rules_read_speech(rule, said_aloud, expected):
    assert READ[rule](said_aloud) == expected


def test_every_sentence_and_answer_exists_in_tamil():
    assert set(tamil.TEXT) == set(replies.TEXT) and set(tamil.TIMES) == set(replies.SPOKEN["en"])
    assert all(tamil.is_tamil(entry["ta"]) for entry in rag.load_entries())


def ta(intent, **values):
    return said(intent, language="ta", **values)


def test_a_tamil_call_from_greeting_to_confirmation(demo_day):
    greeting = runner.start_call("V05", language="ta")["agent_says"]
    assert tamil.is_tamil(greeting) and greeting.endswith(replies.MENU)
    call = Call("V05", ta("give_details", appliance="fridge", problem="not cooling"),
                ta("give_details", landmark="near the temple", time_phrase="அந்த நேரம்"))
    for words_said, kind in [("1", "key"), ("ஃப்ரிட்ஜ்ல கூலிங் இல்ல.", "text"), ("கோயில் பக்கத்துல, அந்த நேரம் சரி.", "text")]:
        call.send(words_said, kind=kind)
        assert tamil.is_tamil(call.last["agent_reply"])
    assert where("V05") == ("confirmed", "Bala", "11:00") and state("V05")["tickets"] == 0


def test_a_full_time_in_tamil(demo_day):
    call = Call("V07", ta("give_details", appliance="geyser", problem="not heating"), ta("give_details", landmark="opposite the school"),
                ta("reschedule", time_phrase="காலை 9 மணிக்கு", requested_window="09:00"), ta("confirm", requested_window="16:00"))
    call.send("3")
    for words_said in ("கீசர் சூடாகல.", "ஸ்கூல் எதிர்ல.", "காலை 9 மணிக்கு வர முடியுமா?"):
        call.send(words_said)
    assert where("V07") == ("booked", "Asha", "14:00") and "மாலை 4" in call.last["agent_reply"]
    call.send("சரிங்க.")
    assert where("V07") == ("confirmed", "Bala", "16:00")


def test_only_a_clear_tamil_yes_cancels(demo_day):
    call = Call("V04", ta("cancel"), ta("unclear"), ta("cancel"))
    call.send("எனக்கு விசிட் வேண்டாம், கேன்சல் பண்ணணும்.")
    call.send("ஆமா? என்ன சொன்னீங்க?")
    assert where("V04")[0] == "booked"
    call.send("ஆமாங்க.")
    assert where("V04")[0] == "cancelled"


@pytest.mark.parametrize("visit,words_said,code", [
    ("V06", "மைக்ரோவேவ்ல இருந்து கருகுற வாசனை வருது.", "urgent"), ("V09", "எனக்கு திரும்ப கால் பண்ணாதீங்க.", "opt_out"),
    ("V06", "माइक्रोवेव से बर्निंग स्मेल आ रही है।", "urgent"), ("V09", "मुझे दोबारा call मत करना।", "opt_out")])
def test_danger_and_opt_out_need_no_ai(demo_day, visit, words_said, code):
    call = Call(visit)
    call.send(words_said)
    assert where(visit)[0] == "held" and tickets(visit)[0]["reason_code"] == code and call.model.calls == 0
