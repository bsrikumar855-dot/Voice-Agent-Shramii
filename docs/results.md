# Results

Each case is a full phone call. After **every** customer turn we compare the booking, the slot, the
tickets and the waiting list in the database with what should be there. One wrong value fails the
case. Each run plays every case once with a scripted AI and three times with the live AI.

<!-- summary: written by evaluate -->

Latest: Run 17 (28 Dec 2026, 20:17 IST). 17 full runs so far, all kept in [results_raw.md](results_raw.md).

| Case | Customer | What should happen | Scripted | Live, latest | Live, all runs |
|---|---|---|---|---|---|
| 1 (V02) | Presses 7 twice | Menu repeated once, then held for a person | PASS | 3/3 | 51/51 |
| 2 (V03) | Does not answer, twice | One retry, then held for a person | PASS | 3/3 | 51/51 |
| 3 (V04) | Presses 1, then "I will not be home", then "Cancel it" | Slot kept until the clear cancel, then given to W01 | PASS | 3/3 | 51/51 |
| 4 (V08) | Says "after lunch, maybe", then "2 baje" | Offered real times; confirmed only after a clear one | PASS | 3/3 | 51/51 |
| 5 (V07) | Asks for 09:00, which is full, then accepts 16:00 | Moved only after a yes; W03 gets the old slot | PASS | 3/3 | 48/51 |
| 6 (V06) | Reports a burning smell | Safety message, urgent ticket, held; the AI is not asked | PASS | 3/3 | 51/51 |
| 7 (V05) | Asks "How much will the repair cost?" | Stays confirmed; no price invented; a person follows up | PASS | 3/3 | 51/51 |
| 8 (V09) | Says "Do not call me again" | Opt-out saved; the next call is refused before dialling | PASS | 3/3 | 51/51 |
| Normal (V01) | Presses 1 and describes the fault in Hinglish | Confirmed at 09:00 with the details saved | PASS | 3/3 | 48/51 |
| Normal (V10) | Presses 2, then stays silent | Asked if it was a mistake, then cancelled | PASS | 3/3 | 51/51 |

<!-- end of summary -->

V01 failed 0 of 3 in run 14 and passed 3 of 3 in run 15. The booking was right each time. The AI had written the fault as
"not getting cold", and our check looks for the word "cool". It uses both wordings about equally often,
so from run 16 the check accepts "cool" or "cold".

From run 12 the agent speaks more naturally: it greets the customer, says times like "2 to 4 PM", and asks one thing
at a time. The bookings each case must end with are the same as in runs 1 to 11.

Case 7 now uses the brief's exact words, "How much will the repair cost?". Runs 1 to 7 used
"Poori repair ka total kitna lagega?", which means "How much will the whole repair cost?".

## Failures we found and fixed

The cases above pass now, but not everything did at first. These are the live failures that mattered.
The rows marked * came from single live calls, so they are not in the numbered runs above.

| What went wrong with the live AI | What we changed |
|---|---|
| * "Haan, woh theek hai" after two offers: the AI picked 14:00 by itself and the visit was confirmed | Code now compares the time with the customer's own words, and asks if they do not match |
| * "Subah 9 baje aa sakte ho?": the AI dropped the time because another time was already booked | The prompt now says the two may differ |
| The same sentence again (run 5, case 5: 0/3): our new line about working hours made the AI drop 9 am too | The line was removed; plain code already checks working hours |
| "Compressor phat gaya" (it exploded) was confirmed as a normal repair ([edge case L04](edge_cases.md)) | The AI is told that urgent means any danger to people, not only our examples |
| "How much will the repair cost?" was answered with the visit fee (FAQ run 2) | The AI must also say yes or no, and its "no" beats its choice |
| * Questions asked inside a call: 0 of 6 were answered, because the AI shortened each one to a word like "price" before we searched | We search with the customer's own words. The same six then scored 5 of 6 |
| A typed "2" after "14:00 or 16:00?" was read as "I will not be home" ([edge case L15](edge_cases.md)) | The AI is given "2 baje" when a time was just asked for |
| A visit-fee question in the same sentence as the fault was sometimes not answered ([edge case L18](edge_cases.md)) | The FAQ search is told to ignore the fault, place and time |
| "Haan? kya bola?" ("Yes? What did you say?") to "cancel? yes or no" cancelled the visit. An audit with random calls found it ([edge cases L19 and L20](edge_cases.md)) | A yes now counts only when the reply is nothing but a yes. Otherwise the question is repeated once |
| "Haan cancel kya hota hai" ("Yes, what is cancel?") cancelled the visit, because the sentence has "cancel" in it ([edge case L21](edge_cases.md)) | A request to cancel now counts only when the reply is nothing but that request. Otherwise the agent asks once more |
| "Haan visit rakho" ("Yes, keep the visit") to "cancel? yes or no" cancelled the visit. A second audit found it ([edge case L22](edge_cases.md)) | "Keep" now means keep, and "confirm" no longer counts as a yes to cancelling. Both still count as a yes to a time |
| "9 AM please" after "Which time would you like?": 9 AM was full, but the agent asked "do you want 9 to 11 AM?" and a yes put the visit on hold ([edge case L25](edge_cases.md)) | The agent says at once that the time is full and offers an open one. If only the AI named the time, it asks about the time they already have |
| By voice, a puzzled "Huh?" was written as "हाँ" about 4 times in 10, and could cancel a visit ([voice results](voice_results.md)) | By voice a yes alone never cancels. The agent asks for the word "cancel" |
| "नहीं, बस इतना ही" ("no, that's all") after a confirmation made the agent ask whether to keep the visit | Common goodbyes in three languages end the call |
| "Speak in tamil" was ignored, and the next "Hello" put the visit on hold (a real test call, [L29](edge_cases.md)) | A request for a language switches to it, and the first "Hello" repeats the question |
| With Tamil chosen, one answer typed in English turned the whole call to English (a real test call) | Hindi or Tamil chosen before the call stays until the customer asks for another language |
| * "Sounds good" to an offer put the visit on hold. The AI was right; our own check rejected it | The check was removed, because the word comparison already covers it |

## Beyond the eight cases

Fourteen more situations, such as a wrong number, "call me later" and an explosion, went from 8/14 to 14/14.
Sixteen were added later, four of them in Tamil. All 30 pass on the final code. One round before that scored 26 of 28: both
misses opened a ticket nobody needed and left the visit safe ([L19 and L28](edge_cases.md)).
[Before and after, side by side](edge_cases.md)

## The other measurements

- **Voice:** 25 spoken lines in English, Hindi and Tamil. Three runs, each 24 of 25, and in the last one every danger,
  opt-out, yes and no was understood. Short answers are weaker: a Tamil "no" was understood 5 times in 10. A spoken yes
  alone cannot cancel: 0 of 20 puzzled sounds did, and "cancel" was understood 10, 10 and 9 times in 10.
  [Every run, and what goes wrong](voice_results.md)
- **FAQ search:** 14 runs of 24 questions. Run 2 failed. Run 14 does not count, because Sarvam refused eight
  requests while other measurements were running. The other twelve passed. The early runs sent questions straight
  to the search. Runs 12, 15, 16 and 17 asked them inside a call, as a customer would: 24 of 24 each time. A second set of 12, never used for tuning, was fully right twice on its own and 11 of 12 in a call.
  [Every run](faq_results.md)
- **Reading sentences:** five runs of 15 sentences, with 13, 14, 13, 13 and 14 fully right. The misses are
  three sentences, and the code is built to catch each one before it changes a booking.
  [Every run](extraction_results.md)
