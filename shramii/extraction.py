"""Detail agent's model call: prompt, validation and the only retry."""

from langchain_core.messages import SystemMessage
from langchain_core.prompts import ChatPromptTemplate

from shramii.models import CustomerReply

ATTEMPTS = 2

SYSTEM = """You read one reply from a customer about an appliance repair visit booked for tomorrow.
The reply may be English, Hindi in Devanagari or Hinglish. Fill the schema. Never guess.

- appliance, problem, landmark: short English phrases, or null if not said.
- time_phrase: the customer's own words about the time, or null.
- requested_window: "09:00" (9 to 11), "11:00" (11 to 1), "14:00" (2 to 4) or "16:00" (4 to 6).
  Use null if no time was said or the time is vague.
- other_day: the customer's words for a day other than tomorrow, or null.
- question: the customer's question, or null.
- intent: give_details when they describe the problem, place or time. question only when the
  reply asks something and nothing else.
- urgent: true for a burning smell, smoke, sparks, electric shock or gas leak.
- opt_out: true only if they ask not to be called again.

Examples:
"My washing machine is not spinning, behind the city library, around 2 to 4."
-> give_details, appliance "washing machine", problem "not spinning", landmark "behind the city library",
   time_phrase "around 2 to 4", requested_window "14:00", language en
"एसी से पानी टपक रहा है, स्कूल के सामने, दोपहर 11 से 1 बजे।"
-> give_details, appliance "AC", problem "water leaking", landmark "opposite the school",
   time_phrase "दोपहर 11 से 1 बजे", requested_window "11:00", language hi
"Lunch ke baad kabhi aa jaana, shayad."
-> give_details, time_phrase "Lunch ke baad kabhi", requested_window null, language hinglish"""

PROMPT = ChatPromptTemplate.from_messages([SystemMessage(SYSTEM), ("human", "{text}")])


class ExtractionFailed(RuntimeError):
    pass


def extract(model, text: str) -> CustomerReply:
    """Call the model at most twice. A malformed reply counts as a failure."""
    messages = PROMPT.invoke({"text": text}).to_messages()
    last_error: Exception | None = None
    for _ in range(ATTEMPTS):
        try:
            reply = model.invoke(messages)
            if not isinstance(reply, CustomerReply):
                raise ValueError("model did not return a CustomerReply")
            return reply
        except Exception as error:
            last_error = error
    raise ExtractionFailed(f"no valid reply after {ATTEMPTS} attempts") from last_error
