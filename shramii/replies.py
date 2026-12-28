"""What the agent says, and the log records, built from what was actually committed."""

import re

from shramii import tamil

# The brief's wording, kept exactly. It is read in English to everyone.
MENU = "Press 1 to confirm tomorrow’s visit, 2 to cancel, 3 to reschedule."

# How a visit time is said aloud. Staff screens and logs keep 14:00.
SPOKEN = {
    "en": {"09:00": "9 to 11 AM", "11:00": "11 AM to 1 PM", "14:00": "2 to 4 PM", "16:00": "4 to 6 PM"},
    "hinglish": {"09:00": "subah 9 se 11 baje", "11:00": "11 se 1 baje", "14:00": "dopahar 2 se 4 baje",
                 "16:00": "shaam 4 se 6 baje"},
    "hi": {"09:00": "सुबह 9 से 11 बजे", "11:00": "11 से 1 बजे", "14:00": "दोपहर 2 से 4 बजे", "16:00": "शाम 4 से 6 बजे"},
}
OR = {"en": " or ", "hinglish": " ya ", "hi": " या "}

TEXT = {
    "greeting": {
        "en": "Hello! This is the automated assistant from Shramii call desk, about your repair visit tomorrow, {time}. You can talk to me in English, Hindi or Tamil.",
        "hinglish": "Namaste! Main Shramii call desk ka automated assistant bol raha hoon. Kal {time} aapki repair visit hai. Aap Hindi, English ya Tamil mein baat kar sakte hain.",
        "hi": "नमस्ते! मैं श्रमी कॉल डेस्क का ऑटोमेटेड असिस्टेंट बोल रहा हूँ। कल {time} आपकी रिपेयर विज़िट है। आप हिंदी, इंग्लिश या तमिल में बात कर सकते हैं।"},
    "language_ok": {
        "en": "Sure, we can speak in English.",
        "hinglish": "Zaroor, hum Hindi mein baat kar sakte hain.",
        "hi": "ज़रूर, हम हिंदी में बात कर सकते हैं।"},
    "ask_details": {
        "en": "Great, thank you. Which appliance is giving you trouble, and what is wrong with it?",
        "hinglish": "Bahut badhiya, dhanyavaad. Kaunsi machine mein dikkat hai, aur kya ho raha hai?",
        "hi": "बहुत बढ़िया, धन्यवाद। कौन सी मशीन में दिक्कत है, और क्या हो रहा है?"},
    "ask_details_move": {
        "en": "Sure, we can change the time. First, which appliance is giving you trouble, and what is wrong with it?",
        "hinglish": "Zaroor, time badal sakte hain. Pehle batayein, kaunsi machine mein dikkat hai, aur kya ho raha hai?",
        "hi": "ज़रूर, समय बदल सकते हैं। पहले बताइए, कौन सी मशीन में दिक्कत है, और क्या हो रहा है?"},
    "ask_appliance": {
        "en": "Okay. Which appliance is it?",
        "hinglish": "Achha. Kaunsi machine hai?",
        "hi": "अच्छा। कौन सी मशीन है?"},
    "ask_problem": {
        "en": "Okay. And what is wrong with it?",
        "hinglish": "Achha. Usmein kya dikkat hai?",
        "hi": "अच्छा। उसमें क्या दिक्कत है?"},
    "ask_landmark": {
        "en": "Got it. Is there a landmark near your home, so the technician can find it easily?",
        "hinglish": "Samajh gaya. Ghar ke paas koi landmark hai, jisse technician ko dhoondhne mein aasani ho?",
        "hi": "समझ गया। घर के पास कोई लैंडमार्क है, जिससे टेक्नीशियन को ढूँढने में आसानी हो?"},
    "ask_landmark_and_time": {
        "en": "Got it. Is there a landmark near your home? And is tomorrow, {current}, still okay for you?",
        "hinglish": "Samajh gaya. Ghar ke paas koi landmark hai? Aur kal {current} ka time theek rahega?",
        "hi": "समझ गया। घर के पास कोई लैंडमार्क है? और कल {current} का समय ठीक रहेगा?"},
    "confirmed": {
        "en": "Done! Your visit is confirmed for tomorrow, {time}.",
        "hinglish": "Ho gaya! Aapki visit kal {time} ke liye confirm hai.",
        "hi": "हो गया! आपकी विज़िट कल {time} के लिए पक्की है।"},
    "already_confirmed": {
        "en": "Your visit is already confirmed for {time} tomorrow.",
        "hinglish": "Aapki visit kal {time} ke liye pehle se confirm hai.",
        "hi": "आपकी विज़िट कल {time} के लिए पहले से पक्की है।"},
    "moved": {
        "en": "Done! Your visit is moved to tomorrow, {time}, and confirmed.",
        "hinglish": "Ho gaya! Aapki visit ab kal {time} hai, aur confirm hai.",
        "hi": "हो गया! आपकी विज़िट अब कल {time} है, और पक्की है।"},
    "anything_else": {"en": "Anything else?", "hinglish": "Aur kuch?", "hi": "और कुछ?"},
    "goodbye": {
        "en": "Thank you. Have a good day!",
        "hinglish": "Dhanyavaad. Aapka din shubh ho!",
        "hi": "धन्यवाद। आपका दिन शुभ हो!"},
    "cancel_check": {
        "en": "I'll cancel your {time} visit. Say no now if that's a mistake.",
        "hinglish": "Main aapki {time} ki visit cancel kar raha hoon. Agar galti hai to abhi 'nahi' boliye.",
        "hi": "मैं आपकी {time} की विज़िट रद्द कर रहा हूँ। अगर गलती है तो अभी 'नहीं' बोलिए।"},
    "kept": {
        "en": "Okay, I have not cancelled it.",
        "hinglish": "Theek hai, maine cancel nahi kiya.",
        "hi": "ठीक है, मैंने रद्द नहीं किया।"},
    "cancelled": {
        "en": "Your {time} visit is cancelled.",
        "hinglish": "Aapki {time} ki visit cancel ho gayi hai.",
        "hi": "आपकी {time} की विज़िट रद्द हो गई है।"},
    "released": {
        "en": "I have released tomorrow's {time} slot.",
        "hinglish": "Maine kal ka {time} ka slot chhod diya hai.",
        "hi": "मैंने कल का {time} का स्लॉट छोड़ दिया है।"},
    "arrange_day": {
        "en": "A person will contact you to arrange the new day.",
        "hinglish": "Naya din tay karne ke liye hamari team aapse sampark karegi.",
        "hi": "नया दिन तय करने के लिए हमारी टीम आपसे संपर्क करेगी।"},
    "cancel_or_reschedule": {
        "en": "Would you like to cancel or reschedule?",
        "hinglish": "Aap cancel karna chahenge ya time badalna?",
        "hi": "आप रद्द करना चाहेंगे या समय बदलना?"},
    "offer_keep_or_move": {
        "en": "Right now your visit is {current}. Shall I keep that, or move it to {others}?",
        "hinglish": "Abhi aapki visit {current} hai. Yahi rakhoon, ya {others} kar doon?",
        "hi": "अभी आपकी विज़िट {current} है। यही रखूँ, या {others} कर दूँ?"},
    "offer_keep_only": {
        "en": "There is no other opening. Shall I keep {current}?",
        "hinglish": "Koi aur slot khali nahi hai. {current} hi rakhein?",
        "hi": "कोई दूसरा समय खाली नहीं है। {current} ही रखें?"},
    "offer_time": {
        "en": "Which time would you like: {offered}?",
        "hinglish": "Aapko kaunsa time theek rahega: {offered}?",
        "hi": "आपको कौन सा समय ठीक रहेगा: {offered}?"},
    "window_full": {
        "en": "Sorry, {asked} is already full. I can do {offered} instead. Does that work?",
        "hinglish": "Maaf kijiye, {asked} bhar chuka hai. Uski jagah {offered} ho sakta hai. Chalega?",
        "hi": "माफ़ कीजिए, {asked} भर चुका है। उसकी जगह {offered} हो सकता है। चलेगा?"},
    "window_full_none": {
        "en": "{asked} is full and there is no other opening. Shall I keep {current}?",
        "hinglish": "{asked} full hai aur koi aur slot nahi hai. {current} hi rakhein?",
        "hi": "{asked} जगह नहीं है और कोई दूसरा समय खाली नहीं है। {current} ही रखें?"},
    "slot_taken": {
        "en": "That time was just taken. I can offer {offered}.",
        "hinglish": "Woh time abhi bhar gaya. {offered} ho sakta hai.",
        "hi": "वह समय अभी भर गया। {offered} हो सकता है।"},
    "ask_release": {
        "en": "I cannot book another day on this call. Should I release tomorrow's {time} slot?",
        "hinglish": "Is call par doosra din book nahi ho sakta. Kya kal ka {time} ka slot chhod doon?",
        "hi": "इस कॉल पर दूसरा दिन बुक नहीं हो सकता। क्या कल का {time} का स्लॉट छोड़ दूँ?"},
    "check_time": {
        "en": "Just to check: do you want {check}? Please say yes or no.",
        "hinglish": "Bas confirm kar loon: kya aapko {check} chahiye? Haan ya nahi boliye.",
        "hi": "बस पक्का कर लूँ: क्या आपको {check} चाहिए? हाँ या नहीं बोलिए।"},
    "check_keep": {
        "en": "Should I keep your {current} visit? Please say yes or no.",
        "hinglish": "Kya aapki {current} ki visit rakhoon? Haan ya nahi boliye.",
        "hi": "क्या आपकी {current} की विज़िट रखूँ? हाँ या नहीं बोलिए।"},
    "check_cancel": {
        "en": "Do you want to cancel your {time} visit? Please say yes or no.",
        "hinglish": "Kya aap apni {time} ki visit cancel karna chahte hain? Haan ya nahi boliye.",
        "hi": "क्या आप अपनी {time} की विज़िट रद्द करना चाहते हैं? हाँ या नहीं बोलिए।"},
    "keep_tomorrow": {
        "en": "Okay, we will keep tomorrow.",
        "hinglish": "Theek hai, kal ka hi rakhte hain.",
        "hi": "ठीक है, कल का ही रखते हैं।"},
    "person_will_contact": {
        "en": "A person will contact you. Your visit stays confirmed for {time} tomorrow.",
        "hinglish": "Hamari team ka koi vyakti aapse sampark karega. Aapki kal {time} ki visit confirm rahegi.",
        "hi": "हमारी टीम का कोई व्यक्ति आपसे संपर्क करेगा। आपकी कल {time} की विज़िट पक्की रहेगी।"},
    "call_later": {
        "en": "No problem. We will call you once more later.",
        "hinglish": "Koi baat nahi. Hum aapko baad mein ek baar aur call karenge.",
        "hi": "कोई बात नहीं। हम आपको बाद में एक बार और कॉल करेंगे।"},
    "not_understood": {"en": "Sorry, I did not catch that.", "hinglish": "Maaf kijiye, samajh nahi aaya.",
                       "hi": "माफ़ कीजिए, समझ नहीं आया।"},
    "wrong_key": {"en": "Sorry, that is not an option.", "hinglish": "Maaf kijiye, yeh option nahi hai.",
                  "hi": "माफ़ कीजिए, यह विकल्प नहीं है।"},
    "hold": {
        "en": "Our team will check this and contact you. The technician will not come until then.",
        "hinglish": "Hamari team isko check karke aapse sampark karegi. Tab tak technician nahi aayega.",
        "hi": "हमारी टीम इसे देखकर आपसे संपर्क करेगी। तब तक टेक्नीशियन नहीं आएगा।"},
    "unreadable": {
        "en": "Sorry, I could not understand that. A person will check your visit.",
        "hinglish": "Maaf kijiye, main samajh nahi paaya. Hamari team aapki visit check karegi.",
        "hi": "माफ़ कीजिए, मैं समझ नहीं पाया। हमारी टीम आपकी विज़िट देखेगी।"},
    "question_unknown": {
        "en": "I don't have that information. A person will follow up.",
        "hinglish": "Yeh jaankari mere paas nahi hai. Hamari team aapko batayegi.",
        "hi": "यह जानकारी मेरे पास नहीं है। हमारी टीम आपको बताएगी।"},
    "urgent": {
        "en": "Please stay away from the appliance. Our team will look at this urgently.",
        "hinglish": "Kripya us machine se door rahiye. Hamari team ise turant dekhegi.",
        "hi": "कृपया उस मशीन से दूर रहिए। हमारी टीम इसे तुरंत देखेगी।"},
    "urgent_gas": {
        "en": "Please leave the area now. From a safe place, call the LPG emergency number 1906. "
              "A person will review this.",
        "hinglish": "Kripya turant wahan se hat jaiye. Surakshit jagah se gas emergency number 1906 par call karein. "
                    "Hamari team ka koi vyakti ise dekhega.",
        "hi": "कृपया तुरंत वहाँ से हट जाइए। सुरक्षित जगह से गैस आपातकालीन नंबर 1906 पर कॉल करें। "
              "हमारी टीम का कोई व्यक्ति इसे देखेगा।"},
    "opt_out": {
        "en": "Understood. We will not call you again. Goodbye.",
        "hinglish": "Theek hai. Hum aapko dobara call nahi karenge. Namaste.",
        "hi": "ठीक है। हम आपको दोबारा कॉल नहीं करेंगे। नमस्ते।"},
    "not_changed": {
        "en": "I could not change your visit.",
        "hinglish": "Main aapki visit badal nahi paaya.",
        "hi": "मैं आपकी विज़िट बदल नहीं पाया।"},
}
for _name, _sentence in tamil.TEXT.items():
    TEXT[_name]["ta"] = _sentence
SPOKEN["ta"], OR["ta"] = tamil.TIMES, " அல்லது "
# These promise contact, so an opted-out customer never hears them.
PROMISES_CONTACT = {"question_unknown", "hold", "unreadable", "arrange_day", "call_later",
                    "person_will_contact"}
BOTH = "english then hinglish"


def spoken(windows: list, language: str) -> str:
    """["14:00", "16:00"] as a customer would say it: "2 to 4 PM or 4 to 6 PM"."""
    names = SPOKEN.get(language, SPOKEN["en"])
    return OR.get(language, OR["en"]).join(names[w] for w in windows if w)


def opening(window: str | None, language: str) -> str:
    """Who is calling and when the visit is, then the brief's own sentence."""
    if not window:
        return MENU
    return f"{TEXT['greeting'].get(language, TEXT['greeting']['en']).format(time=spoken([window], language))} {MENU}"


def say(outcome: dict, language: str) -> str:
    """Turn the committed outcome into one combined reply."""
    if language == BOTH:
        return f"{say(outcome, 'en')} {say(outcome, 'hinglish')}"
    now = outcome.get("window_now") or outcome.get("window_before")
    offered = outcome.get("offered") or []
    values = {
        "time": spoken([now], language), "current": spoken([now], language),
        "asked": spoken([outcome.get("window_asked")], language),
        "check": spoken([(outcome.get("check") or {}).get("window")], language),
        "offered": spoken(offered, language),
        "others": spoken([w for w in offered if w != outcome.get("window_now")], language),
    }
    parts = []
    for name in outcome.get("say") or []:
        if name == "menu":
            parts.append(MENU)
        elif name == "faq_answer":
            parts.append(outcome.get("faq_answer") or "")
        elif not (outcome.get("opted_out") and name in PROMISES_CONTACT):
            parts.append(TEXT[name].get(language, TEXT[name]["en"]).format(**values))
    text = " ".join(part for part in parts if part)
    return re.sub(r"(^|[.!?] )([a-z])", lambda m: m[1] + m[2].upper(), text)  # "Shaam 4 se 6 baje ho sakta hai."


def records(outcome: dict, context: dict) -> list[tuple[str, dict]]:
    """Transcript turn and decision log for one event, using the committed outcome."""
    event_id, reply = context["event_id"], context.get("reply")
    log = {
        "_id": event_id, "visit_id": context["visit_id"], "thread_id": context.get("thread_id"),
        **{k: outcome.get(k) for k in ("action", "reason_code", "reason", "priority", "blocks_visit", "technician")},
        "route": "human" if outcome.get("tickets") else context.get("node"),
        "faq_entry": (outcome.get("faq") or {}).get("choice"), "faq": outcome.get("faq"),
        "trace_id": context.get("trace_id"),
        "requested_slot": outcome.get("window_asked") or (reply or {}).get("requested_window"),
        "slots_offered": outcome.get("offered") or [],
        "customer_choice": context.get("value") if context.get("kind") == "key" else (reply or {}).get("intent"),
        "waitlist_promoted": outcome.get("promoted"),
    }
    documents = [("decision_logs", log)]
    if context.get("kind") in ("key", "text", "no_answer"):
        turn = {"order": context.get("turn"), "agent": context.get("heard"), "kind": context["kind"],
                "reply": context.get("value"), "extracted": reply, "language": (reply or {}).get("language"),
                "agent_reply": outcome["reply"]}
        documents.insert(0, ("calls", {"thread_id": context["thread_id"], "visit_id": context["visit_id"],
                                       "attempt": context.get("attempt"), "event_id": event_id, "turn": turn}))
    return documents
