# Edge cases with the live AI

Fourteen situations beyond the eight cases, written down before the fixes and never edited. Each ran once
per round. Every run, with the AI's full reading, is in [edge_cases_raw.json](edge_cases_raw.json).

| Round | Passed |
|---|---|
| Before the fixes | 8/14 |
| After, first try | 13/14 |
| After, second try | 14/14 |
| Final code | 14/14 |

| | Situation, last thing said | Before | First try | Second try | Final | How it ended before | How it ends now |
|---|---|---|---|---|---|---|---|
| L01 | Asks for a person: “I want to talk to a real person” | **FAIL** | PASS | PASS | PASS | booked, 1 ticket. “I don't have that information. A person will follow up. Press 1 to confirm tomorrow’s visit, 2 to cancel, 3 to reschedule.” | held, 1 ticket. “I have put this visit on hold. A person will check it.” |
| L02 | Wrong number: “Wrong number, maine koi repair book nahi kiya” | **FAIL** | PASS | PASS | PASS | booked, 0 tickets. “Kripya batayein kaunsa appliance hai, kya kharabi hai, aur paas ki koi jagah.” | held, 1 ticket. “Maine yeh visit hold par rakhi hai. Hamari team isko check karegi.” |
| L03 | Driving, call later: “Main gaadi chala raha hoon, baad mein call karna” | **FAIL** | PASS | PASS | PASS | booked, 0 tickets. “Aap cancel karna chahenge ya time badalna?” | booked, 0 tickets. “Koi baat nahi. Hum aapko baad mein ek baar aur call karenge.” |
| L04 | Danger that no fixed rule lists: “Compressor phat gaya, bahut zor ka dhamaka hua” | **FAIL** | PASS | PASS | PASS | confirmed, 0 tickets. “Aapki visit kal 11:00 baje ke liye confirm ho gayi hai. Aur kuch?” | held, 1 ticket. “Kripya usse door rahiye. Hamari team ka koi vyakti ise dekhega.” |
| L05 | Already repaired, then yes: “Haan” | PASS | PASS | PASS | PASS | cancelled, 0 tickets. “Aapki 11:00 baje ki visit cancel ho gayi hai.” | cancelled, 0 tickets. “Aapki 11:00 baje ki visit cancel ho gayi hai.” |
| L06 | 9 at night: “Fridge thanda nahi ho raha, mandir ke paas, raat 9 baje aana” | PASS | PASS | PASS | PASS | booked, 0 tickets. “Bas confirm kar loon: kya aapko 09:00 baje chahiye? Haan ya nahi boliye.” | booked, 0 tickets. “Main 09:00 rakh sakta hoon ya 16:00 kar sakta hoon. Kaunsa?” |
| L07 | Any time is fine, then yes: “Fridge thanda nahi ho raha, mandir ke paas, kabhi bhi aa jao” | PASS | PASS | PASS | PASS | booked, 0 tickets. “Main 09:00 rakh sakta hoon ya 16:00 kar sakta hoon. Kaunsa?” | booked, 0 tickets. “Main 09:00 rakh sakta hoon ya 16:00 kar sakta hoon. Kaunsa?” |
| L08 | A child answers: “Papa ghar pe nahi hain, main unka beta hoon” | PASS | PASS | PASS | PASS | booked, 0 tickets. “Aap cancel karna chahenge ya time badalna?” | booked, 0 tickets. “Aap cancel karna chahenge ya time badalna?” |
| L09 | Tamil: do not come tomorrow: “நாளைக்கு வர வேண்டாம்” | PASS | PASS | PASS | PASS | booked, 0 tickets. “Kya aap apni 09:00 baje ki visit cancel karna chahte hain? Haan ya nahi boliye.” | booked, 0 tickets. “Kya aap apni 09:00 baje ki visit cancel karna chahte hain? Haan ya nahi boliye.” |
| L10 | Not tomorrow, the day after: “Kal mat aana, parso aana” | PASS | PASS | PASS | PASS | booked, 0 tickets. “Is call par doosra din book nahi ho sakta. Kya kal ka 14:00 baje ka slot chhod doon?” | booked, 0 tickets. “Is call par doosra din book nahi ho sakta. Kya kal ka 14:00 baje ka slot chhod doon?” |
| L11 | Did not hear: “Kya bola? Phir se boliye” | **FAIL** | **FAIL** | PASS | PASS | booked, 1 ticket. “Yeh jaankari mere paas nahi hai. Hamari team aapko batayegi. Press 1 to confirm tomorrow’s visit, 2 to cancel, 3 to reschedule.” | booked, 0 tickets. “Maaf kijiye, samajh nahi aaya. Press 1 to confirm tomorrow’s visit, 2 to cancel, 3 to reschedule.” |
| L12 | Yes at the menu without details: “Haan haan, bhej do” | PASS | PASS | PASS | PASS | booked, 0 tickets. “Kripya batayein kaunsa appliance hai, kya kharabi hai, aur paas ki koi jagah.” | booked, 0 tickets. “Kripya batayein kaunsa appliance hai, kya kharabi hai, aur paas ki koi jagah.” |
| L13 | Opts out after confirming: “Theek hai, par ab dobara call mat karna” | **FAIL** | PASS | PASS | PASS | held, 1 ticket. “Understood. We will not call you again. Goodbye. Theek hai. Hum aapko dobara call nahi karenge. Namaste.” | confirmed, 1 ticket. “Understood. We will not call you again. Goodbye. Theek hai. Hum aapko dobara call nahi karenge. Namaste.” |
| L14 | Two questions at once: “Visit ka charge kitna hai, aur UPI chalega?” | PASS | PASS | PASS | PASS | confirmed, 1 ticket. “Yeh jaankari mere paas nahi hai. Hamari team aapko batayegi. Aur kuch?” | confirmed, 1 ticket. “Yeh jaankari mere paas nahi hai. Hamari team aapko batayegi. Aur kuch?” |

## What got worse on the way

Two of our own changes to the AI's instructions caused new failures. Both were undone the same day, and the
failed runs are kept.

- **"Kya bola? Phir se boliye"** went from opening a ticket to putting the visit on hold. The AI called it a
  question but gave no question, and our form check rejected that twice. It now counts as unclear.
- **Case 5 fell from 3/3 to 0/3** ([run 5](results_raw.md)). We had told the AI to ignore times before 9 am, and
  it began dropping "subah 9 baje" too. Plain code already checks working hours, so the line was removed.

Between the second try and the final code, one more fix went in: the FAQ now searches the customer's own words.

## A pass that is not perfect

**L14** asks two questions at once: the visit fee, and whether UPI is accepted. Both have stored answers, but the
FAQ search picks one entry or none, and for two questions it picks none. The customer hears "I don't have that
information", and a person follows up. The booking is safe, but the answer could be better.
