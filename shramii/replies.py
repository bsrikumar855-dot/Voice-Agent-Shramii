"""What the agent says, and the log records, built from what was actually committed."""

# The brief's wording, kept exactly. It is read in English to everyone.
MENU = "Press 1 to confirm tomorrow’s visit, 2 to cancel, 3 to reschedule."

TEXT = {
    "ask_details": {
        "en": "Thank you. What is the problem, what is nearby, and what time suits you?",
        "hinglish": "Dhanyavaad. Kya problem hai, paas mein kya hai, aur kaunsa time theek rahega?",
        "hi": "धन्यवाद। क्या दिक्कत है, पास में क्या है, और कौन सा समय ठीक रहेगा?"},
    "ask_missing": {
        "en": "Please tell me which appliance it is, what is wrong, and a place nearby.",
        "hinglish": "Kripya batayein kaunsa appliance hai, kya kharabi hai, aur paas ki koi jagah.",
        "hi": "कृपया बताइए कौन सा उपकरण है, क्या खराबी है, और पास की कोई जगह।"},
    "confirmed": {
        "en": "Your visit is confirmed for {time} tomorrow.",
        "hinglish": "Aapki visit kal {time} baje ke liye confirm ho gayi hai.",
        "hi": "आपकी विज़िट कल {time} बजे के लिए पक्की हो गई है।"},
    "already_confirmed": {
        "en": "Your visit is already confirmed for {time} tomorrow.",
        "hinglish": "Aapki visit kal {time} baje ke liye pehle se confirm hai.",
        "hi": "आपकी विज़िट कल {time} बजे के लिए पहले से पक्की है।"},
    "moved": {
        "en": "Your visit is moved to {time} tomorrow and confirmed.",
        "hinglish": "Aapki visit kal {time} baje kar di gayi hai aur confirm hai.",
        "hi": "आपकी विज़िट कल {time} बजे कर दी गई है और पक्की है।"},
    "anything_else": {"en": "Anything else?", "hinglish": "Aur kuch?", "hi": "और कुछ?"},
    "goodbye": {"en": "Thank you. Goodbye.", "hinglish": "Dhanyavaad. Namaste.", "hi": "धन्यवाद। नमस्ते।"},
    "cancel_check": {
        "en": "I'll cancel your {time} visit. Say no now if that's a mistake.",
        "hinglish": "Main aapki {time} baje ki visit cancel kar raha hoon. Agar galti hai to abhi 'nahi' boliye.",
        "hi": "मैं आपकी {time} बजे की विज़िट रद्द कर रहा हूँ। अगर गलती है तो अभी 'नहीं' बोलिए।"},
    "kept": {
        "en": "Okay, I have not cancelled it.",
        "hinglish": "Theek hai, maine cancel nahi kiya.",
        "hi": "ठीक है, मैंने रद्द नहीं किया।"},
    "cancelled": {
        "en": "Your {time} visit is cancelled.",
        "hinglish": "Aapki {time} baje ki visit cancel ho gayi hai.",
        "hi": "आपकी {time} बजे की विज़िट रद्द हो गई है।"},
    "released": {
        "en": "I have released tomorrow's {time} slot.",
        "hinglish": "Maine kal ka {time} baje ka slot chhod diya hai.",
        "hi": "मैंने कल का {time} बजे का स्लॉट छोड़ दिया है।"},
    "arrange_day": {
        "en": "A person will contact you to arrange the new day.",
        "hinglish": "Naya din tay karne ke liye hamari team aapse sampark karegi.",
        "hi": "नया दिन तय करने के लिए हमारी टीम आपसे संपर्क करेगी।"},
    "cancel_or_reschedule": {
        "en": "Would you like to cancel or reschedule?",
        "hinglish": "Aap cancel karna chahenge ya time badalna?",
        "hi": "आप रद्द करना चाहेंगे या समय बदलना?"},
    "offer_keep_or_move": {
        "en": "I can keep {current} or move you to {others}. Which one?",
        "hinglish": "Main {current} rakh sakta hoon ya {others} kar sakta hoon. Kaunsa?",
        "hi": "मैं {current} रख सकता हूँ या {others} कर सकता हूँ। कौन सा?"},
    "offer_keep_only": {
        "en": "There is no other opening. Shall I keep {current}?",
        "hinglish": "Koi aur slot khali nahi hai. {current} hi rakhein?",
        "hi": "कोई दूसरा समय खाली नहीं है। {current} ही रखें?"},
    "offer_time": {
        "en": "Which time works: {offered}?",
        "hinglish": "Kaunsa time theek rahega: {offered}?",
        "hi": "कौन सा समय ठीक रहेगा: {offered}?"},
    "window_full": {
        "en": "{asked} is full. I can offer {offered}. Does that work?",
        "hinglish": "{asked} baje full hai. {offered} baje ho sakta hai. Chalega?",
        "hi": "{asked} बजे जगह नहीं है। {offered} बजे हो सकता है। चलेगा?"},
    "window_full_none": {
        "en": "{asked} is full and there is no other opening. Shall I keep {current}?",
        "hinglish": "{asked} baje full hai aur koi aur slot nahi hai. {current} hi rakhein?",
        "hi": "{asked} बजे जगह नहीं है और कोई दूसरा समय खाली नहीं है। {current} ही रखें?"},
    "slot_taken": {
        "en": "That time was just taken. I can offer {offered}.",
        "hinglish": "Woh time abhi bhar gaya. {offered} baje ho sakta hai.",
        "hi": "वह समय अभी भर गया। {offered} बजे हो सकता है।"},
    "ask_release": {
        "en": "I cannot book another day on this call. Should I release tomorrow's {time} slot?",
        "hinglish": "Is call par doosra din book nahi ho sakta. Kya kal ka {time} baje ka slot chhod doon?",
        "hi": "इस कॉल पर दूसरा दिन बुक नहीं हो सकता। क्या कल का {time} बजे का स्लॉट छोड़ दूँ?"},
    "check_time": {
        "en": "Just to check: do you want {check}? Please say yes or no.",
        "hinglish": "Bas confirm kar loon: kya aapko {check} baje chahiye? Haan ya nahi boliye.",
        "hi": "बस पक्का कर लूँ: क्या आपको {check} बजे चाहिए? हाँ या नहीं बोलिए।"},
    "check_keep": {
        "en": "Should I keep your {current} visit? Please say yes or no.",
        "hinglish": "Kya aapki {current} baje ki visit rakhoon? Haan ya nahi boliye.",
        "hi": "क्या आपकी {current} बजे की विज़िट रखूँ? हाँ या नहीं बोलिए।"},
    "check_cancel": {
        "en": "Do you want to cancel your {time} visit? Please say yes or no.",
        "hinglish": "Kya aap apni {time} baje ki visit cancel karna chahte hain? Haan ya nahi boliye.",
        "hi": "क्या आप अपनी {time} बजे की विज़िट रद्द करना चाहते हैं? हाँ या नहीं बोलिए।"},
    "keep_tomorrow": {
        "en": "Okay, we will keep tomorrow.",
        "hinglish": "Theek hai, kal ka hi rakhte hain.",
        "hi": "ठीक है, कल का ही रखते हैं।"},
    "person_will_contact": {
        "en": "A person will contact you. Your visit stays confirmed for {time} tomorrow.",
        "hinglish": "Hamari team ka koi vyakti aapse sampark karega. Aapki kal {time} baje ki visit confirm rahegi.",
        "hi": "हमारी टीम का कोई व्यक्ति आपसे संपर्क करेगा। आपकी कल {time} बजे की विज़िट पक्की रहेगी।"},
    "call_later": {
        "en": "No problem. We will call you once more later.",
        "hinglish": "Koi baat nahi. Hum aapko baad mein ek baar aur call karenge.",
        "hi": "कोई बात नहीं। हम आपको बाद में एक बार और कॉल करेंगे।"},
    "not_understood": {"en": "Sorry, I did not catch that.", "hinglish": "Maaf kijiye, samajh nahi aaya.",
                       "hi": "माफ़ कीजिए, समझ नहीं आया।"},
    "wrong_key": {"en": "Sorry, that is not an option.", "hinglish": "Maaf kijiye, yeh option nahi hai.",
                  "hi": "माफ़ कीजिए, यह विकल्प नहीं है।"},
    "hold": {
        "en": "I have put this visit on hold. A person will check it.",
        "hinglish": "Maine yeh visit hold par rakhi hai. Hamari team isko check karegi.",
        "hi": "मैंने यह विज़िट होल्ड पर रखी है। हमारी टीम इसे देखेगी।"},
    "unreadable": {
        "en": "Sorry, I could not understand that. A person will check your visit.",
        "hinglish": "Maaf kijiye, main samajh nahi paaya. Hamari team aapki visit check karegi.",
        "hi": "माफ़ कीजिए, मैं समझ नहीं पाया। हमारी टीम आपकी विज़िट देखेगी।"},
    "question_unknown": {
        "en": "I don't have that information. A person will follow up.",
        "hinglish": "Yeh jaankari mere paas nahi hai. Hamari team aapko batayegi.",
        "hi": "यह जानकारी मेरे पास नहीं है। हमारी टीम आपको बताएगी।"},
    "urgent": {
        "en": "Please keep away from it. A person will review this as urgent.",
        "hinglish": "Kripya usse door rahiye. Hamari team ka koi vyakti ise dekhega.",
        "hi": "कृपया उससे दूर रहिए। हमारी टीम का कोई व्यक्ति इसे देखेगा।"},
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
# These promise contact, so an opted-out customer never hears them.
PROMISES_CONTACT = {"question_unknown", "hold", "unreadable", "arrange_day", "call_later",
                    "person_will_contact"}
BOTH = "english then hinglish"


def say(outcome: dict, language: str) -> str:
    """Turn the committed outcome into one combined reply."""
    if language == BOTH:
        return f"{say(outcome, 'en')} {say(outcome, 'hinglish')}"
    values = {
        "time": outcome.get("window_now") or outcome.get("window_before"),
        "current": outcome.get("window_now") or outcome.get("window_before"),
        "asked": outcome.get("window_asked"),
        "check": (outcome.get("check") or {}).get("window"),
        "offered": ", ".join(outcome.get("offered") or []),
        "others": ", ".join(w for w in outcome.get("offered") or [] if w != outcome.get("window_now")),
    }
    parts = []
    for name in outcome.get("say") or []:
        if name == "menu":
            parts.append(MENU)
        elif name == "faq_answer":
            parts.append(outcome.get("faq_answer") or "")
        elif not (outcome.get("opted_out") and name in PROMISES_CONTACT):
            parts.append(TEXT[name].get(language, TEXT[name]["en"]).format(**values))
    return " ".join(part for part in parts if part)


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
