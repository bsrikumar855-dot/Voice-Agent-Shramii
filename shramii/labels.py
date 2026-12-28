"""The plain words the dashboard shows."""

STATUS = {"booked": "Booked, not confirmed", "confirmed": "Confirmed", "held": "On hold", "cancelled": "Cancelled",
          "open": "Open"}
SLIP = {**STATUS, "booked": "Booked"}  # the short form, for a slot on the board
WANTS = {"confirm": "Confirm or say yes", "cancel": "Cancel", "reschedule": "Change the time or day",
         "not_available": "Will not be home", "question": "Ask a question", "opt_out": "No more calls",
         "give_details": "Give details", "unclear": "Not clear", "needs_person": "Speak to a person",
         "call_later": "Be called later"}
UNDERSTOOD = {"appliance": "Appliance", "problem": "Problem", "landmark": "Nearby place", "time_phrase": "Time, in their words",
              "requested_window": "Visit time", "other_day": "Another day", "question": "Question"}
LANGUAGES = {"en": "English", "hi": "Hindi", "hinglish": "Hinglish", "ta": "Tamil"}
CALL_IN = {"en": "English", "hi": "Hindi", "ta": "Tamil", "saved": "As saved"}  # the first one is where a call starts
KEYS = {"1": "1 Confirm", "2": "2 Cancel", "3": "3 Reschedule", "7": "7 Wrong key"}
# The grey hint in the text box, by the question that is open
HINTS = {"menu": "Press 1, 2 or 3, or type what the customer says", "details": "Example: Fridge is not cooling",
         "landmark": "Example: Near the temple, that time is fine", "time_choice": "Example: 2 PM",
         "cancel_or_reschedule": "Example: Change the time", "cancel_check": "Example: No, that was a mistake",
         "check": "Example: Yes", "release": "Example: Yes", "anything_else": "Example: No, that is all"}
ACTIONS = {"confirm": "Confirm the visit", "confirm_safe": "Checked and safe: confirm the visit",
           "cancel": "Cancel the visit", "close": "Close this ticket"}
CALL_REFUSED = {"out_of_date": "This demo day is not tomorrow any more, so the agent cannot call. Reset the demo day first.",
                "suppressed": "This customer asked not to be called. The call was refused before dialling.",
                "held": "This visit is on hold. A person has to decide first: see Human review.",
                "cancelled": "This visit is cancelled, so there is nothing to call about."}
