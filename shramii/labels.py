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
LANGUAGES = {"en": "English", "hi": "Hindi", "hinglish": "Hinglish"}
KEYS = {"1": "1 Confirm", "2": "2 Cancel", "3": "3 Reschedule", "7": "7 Wrong key"}
ACTIONS = {"confirm": "Confirm the visit", "confirm_safe": "Checked and safe: confirm the visit",
           "cancel": "Cancel the visit", "close": "Close this ticket"}
CALL_REFUSED = {"out_of_date": "This demo day is not tomorrow any more, so the agent cannot call. Reset the demo day first.",
                "suppressed": "This customer asked not to be called. The call was refused before dialling.",
                "held": "This visit is on hold. A person has to decide first: see Human review.",
                "cancelled": "This visit is cancelled, so there is nothing to call about."}
