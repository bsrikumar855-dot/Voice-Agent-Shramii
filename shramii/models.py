"""What the model reads out of one customer reply (SPEC.md section 7)."""

from typing import Literal

from pydantic import BaseModel, model_validator


class CustomerReply(BaseModel):
    intent: Literal["confirm", "cancel", "reschedule", "not_available", "question", "opt_out", "give_details", "unclear",
                    "needs_person", "call_later"]
    appliance: str | None
    problem: str | None
    landmark: str | None
    time_phrase: str | None        # the customer's own words
    requested_window: Literal["09:00", "11:00", "14:00", "16:00"] | None   # null when vague
    other_day: str | None          # words such as "day after tomorrow"
    question: str | None
    urgent: bool
    opt_out: bool
    language: Literal["en", "hi", "hinglish", "ta"]

    @model_validator(mode="after")
    def cross_field_checks(self) -> "CustomerReply":
        # A window without time words is fine ("yes" to an offer): decision.check_time tests it
        # against what the customer actually said.
        if self.intent == "question" and not self.question:
            self.intent = "unclear"  # "say that again" comes back this way: ask again, do not reject it
        return self
