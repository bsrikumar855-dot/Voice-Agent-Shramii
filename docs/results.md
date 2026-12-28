# Results

Each case is a full phone call. After **every** customer turn we compare the booking, the slot, the
tickets and the waiting list in the database with what should be there. One wrong value fails the
case. Each run plays every case once with a scripted AI and three times with the live AI.

<!-- summary: written by evaluate -->

Latest: Run 7 (28 Dec 2026, 08:53 IST). 7 full runs so far, all kept in [results_raw.md](results_raw.md).

| Case | Customer | What should happen | Scripted | Live, latest | Live, all runs |
|---|---|---|---|---|---|
| 1 (V02) | Presses 7 twice | Menu repeated once, then held for a person | PASS | 3/3 | 21/21 |
| 2 (V03) | Does not answer, twice | One retry, then held for a person | PASS | 3/3 | 21/21 |
| 3 (V04) | Presses 1, then "I will not be home", then "Cancel it" | Slot kept until the clear cancel, then given to W01 | PASS | 3/3 | 21/21 |
| 4 (V08) | Says "after lunch, maybe", then "2 baje" | Offered real times; confirmed only after a clear one | PASS | 3/3 | 21/21 |
| 5 (V07) | Asks for 09:00, which is full, then accepts 16:00 | Moved only after a yes; W03 gets the old slot | PASS | 3/3 | 18/21 |
| 6 (V06) | Reports a burning smell | Safety message, urgent ticket, held; the AI is not asked | PASS | 3/3 | 21/21 |
| 7 (V05) | Asks what the whole repair will cost | Stays confirmed; no price invented; a person follows up | PASS | 3/3 | 21/21 |
| 8 (V09) | Says "Do not call me again" | Opt-out saved; the next call is refused before dialling | PASS | 3/3 | 21/21 |
| Normal (V01) | Presses 1 and describes the fault in Hinglish | Confirmed at 09:00 with the details saved | PASS | 3/3 | 21/21 |
| Normal (V10) | Presses 2, then stays silent | Asked if it was a mistake, then cancelled | PASS | 3/3 | 21/21 |

<!-- end of summary -->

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
| * "Sounds good" to an offer put the visit on hold. The AI was right; our own check rejected it | The check was removed, because the word comparison already covers it |

## Beyond the eight cases

Fourteen more situations, such as a wrong number, "call me later" and an explosion, went from 8/14 to 14/14.
[Before and after, side by side](edge_cases.md)

## The other two measurements

- **FAQ search:** 10 runs of 24 questions. Nine passed and run 2 failed. The last six were fully right.
  Runs 1 to 11 sent questions straight to the search. Run 12 asked them inside a call, as a customer would:
  24 of 24. A second set of 12, never used for tuning, was fully right twice on its own and 11 of 12 in a call.
  [Every run](faq_results.md)
- **Reading sentences:** four runs of 15 sentences, with 13, 14, 13 and 13 fully right. The misses are
  three sentences, and the code is built to catch each one before it changes a booking.
  [Every run](extraction_results.md)
