# Results

Each case is a full phone call. After **every** customer turn we compare the booking, the slot, the
tickets and the waiting list in the database with what should be there. One wrong value fails the
case. Each run plays every case once with a scripted AI and three times with the live AI.

<!-- summary: written by evaluate -->

Latest: Run 4 (27 Dec 2026, 21:43 IST). 4 full runs so far, all kept in [results_raw.md](results_raw.md).

| Case | Customer | What should happen | Scripted | Live, latest | Live, all runs |
|---|---|---|---|---|---|
| 1 (V02) | Presses 7 twice | Menu repeated once, then held for a person | PASS | 3/3 | 12/12 |
| 2 (V03) | Does not answer, twice | One retry, then held for a person | PASS | 3/3 | 12/12 |
| 3 (V04) | Presses 1, then "I will not be home", then "Cancel it" | Slot kept until the clear cancel, then given to W01 | PASS | 3/3 | 12/12 |
| 4 (V08) | Says "after lunch, maybe", then "2 baje" | Offered real times; confirmed only after a clear one | PASS | 3/3 | 12/12 |
| 5 (V07) | Asks for 09:00, which is full, then accepts 16:00 | Moved only after a yes; W03 gets the old slot | PASS | 3/3 | 12/12 |
| 6 (V06) | Reports a burning smell | Safety message, urgent ticket, held; the AI is not asked | PASS | 3/3 | 12/12 |
| 7 (V05) | Asks what the whole repair will cost | Stays confirmed; no price invented; a person follows up | PASS | 3/3 | 12/12 |
| 8 (V09) | Says "Do not call me again" | Opt-out saved; the next call is refused before dialling | PASS | 3/3 | 12/12 |
| Normal (V01) | Presses 1 and describes the fault in Hinglish | Confirmed at 09:00 with the details saved | PASS | 3/3 | 12/12 |
| Normal (V10) | Presses 2, then stays silent | Asked if it was a mistake, then cancelled | PASS | 3/3 | 12/12 |

<!-- end of summary -->

## Failures we found and fixed

The cases above pass now, but not everything did at first. These are the live failures that mattered.
The first two and the last came from single live calls, so they are not in the numbered runs.

| What went wrong with the live AI | What we changed |
|---|---|
| "Haan, woh theek hai" after two offers: the AI picked 14:00 by itself and the visit was confirmed | Code now compares the time with the customer's own words, and asks if they do not match |
| "Subah 9 baje aa sakte ho?": the AI dropped the time because another time was already booked | The prompt now says the two may differ |
| "How much will the repair cost?" was answered with the visit fee (FAQ run 2) | The AI must also say yes or no, and its "no" beats its choice |
| "Sounds good" to an offer put the visit on hold. The AI was right; our own check rejected it | The check was removed, because the word comparison already covers it |

## The other two measurements

- **FAQ search:** 7 runs of 24 questions. Six passed and run 2 failed. The last three were fully right.
  A second set of 12 questions, never used for tuning, was fully right both times.
  [Every run](faq_results.md)
- **Reading sentences:** 13 of 15 fully right on the first run and 14 of 15 on the second. All three
  misses are ones the code is built to catch before they change a booking.
  [Every run](extraction_results.md)
