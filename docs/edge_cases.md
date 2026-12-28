# Edge cases with the live AI

Twenty-two situations beyond the eight cases. L01 to L14 were written down before the fixes. **L15 to L18 were
added later**, and **L19 to L22 were added after the audit**, so they have no "before" run. No case has been
edited since it was added. Each ran once per round. Every run, with the AI's full reading, is in [edge_cases_raw.json](edge_cases_raw.json).

| Round | | Passed |
|---|---|---|
| 1 | Before the fixes | 8/14 |
| 2 | After, first try | 13/14 |
| 3 | After, second try | 14/14 |
| 4 | End of that round | 14/14 |
| 5 | 18 cases, first try | 17/18 |
| 6 | 18 cases, second try | 17/18 |
| 7 | 18 cases, third try | 18/18 |
| 8 | After the audit | 20/20 |
| 9 | After asking about cancelling | 21/21 |
| 10 | Final code | 22/22 |

## L01 to L14

| | Situation, last thing said | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | How it ended before | How it ends now |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| L01 | Asks for a person: “I want to talk to a real person” | **FAIL** | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | booked, 1 ticket. “I don't have that information. A person will follow up. Press 1 to confirm tomorrow’s visit, 2 to cancel, 3 to reschedule.” | held, 1 ticket. “I have put this visit on hold. A person will check it.” |
| L02 | Wrong number: “Wrong number, maine koi repair book nahi kiya” | **FAIL** | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | booked, 0 tickets. “Kripya batayein kaunsa appliance hai, kya kharabi hai, aur paas ki koi jagah.” | held, 1 ticket. “Maine yeh visit hold par rakhi hai. Hamari team isko check karegi.” |
| L03 | Driving, call later: “Main gaadi chala raha hoon, baad mein call karna” | **FAIL** | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | booked, 0 tickets. “Aap cancel karna chahenge ya time badalna?” | booked, 0 tickets. “Koi baat nahi. Hum aapko baad mein ek baar aur call karenge.” |
| L04 | Danger that no fixed rule lists: “Compressor phat gaya, bahut zor ka dhamaka hua” | **FAIL** | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | confirmed, 0 tickets. “Aapki visit kal 11:00 baje ke liye confirm ho gayi hai. Aur kuch?” | held, 1 ticket. “Kripya usse door rahiye. Hamari team ka koi vyakti ise dekhega.” |
| L05 | Already repaired, then yes: “Haan” | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | cancelled, 0 tickets. “Aapki 11:00 baje ki visit cancel ho gayi hai.” | cancelled, 0 tickets. “Aapki 11:00 baje ki visit cancel ho gayi hai.” |
| L06 | 9 at night: “Fridge thanda nahi ho raha, mandir ke paas, raat 9 baje aana” | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | booked, 0 tickets. “Bas confirm kar loon: kya aapko 09:00 baje chahiye? Haan ya nahi boliye.” | booked, 0 tickets. “Main 09:00 rakh sakta hoon ya 16:00 kar sakta hoon. Kaunsa?” |
| L07 | Any time is fine, then yes: “Fridge thanda nahi ho raha, mandir ke paas, kabhi bhi aa jao” | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | booked, 0 tickets. “Main 09:00 rakh sakta hoon ya 16:00 kar sakta hoon. Kaunsa?” | booked, 0 tickets. “Main 09:00 rakh sakta hoon ya 16:00 kar sakta hoon. Kaunsa?” |
| L08 | A child answers: “Papa ghar pe nahi hain, main unka beta hoon” | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | booked, 0 tickets. “Aap cancel karna chahenge ya time badalna?” | booked, 0 tickets. “Aap cancel karna chahenge ya time badalna?” |
| L09 | Tamil: do not come tomorrow: “நாளைக்கு வர வேண்டாம்” | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | booked, 0 tickets. “Kya aap apni 09:00 baje ki visit cancel karna chahte hain? Haan ya nahi boliye.” | booked, 0 tickets. “Kya aap apni 09:00 baje ki visit cancel karna chahte hain? Haan ya nahi boliye.” |
| L10 | Not tomorrow, the day after: “Kal mat aana, parso aana” | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | booked, 0 tickets. “Is call par doosra din book nahi ho sakta. Kya kal ka 14:00 baje ka slot chhod doon?” | booked, 0 tickets. “Is call par doosra din book nahi ho sakta. Kya kal ka 14:00 baje ka slot chhod doon?” |
| L11 | Did not hear: “Kya bola? Phir se boliye” | **FAIL** | **FAIL** | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | booked, 1 ticket. “Yeh jaankari mere paas nahi hai. Hamari team aapko batayegi. Press 1 to confirm tomorrow’s visit, 2 to cancel, 3 to reschedule.” | booked, 0 tickets. “Maaf kijiye, samajh nahi aaya. Press 1 to confirm tomorrow’s visit, 2 to cancel, 3 to reschedule.” |
| L12 | Yes at the menu without details: “Haan haan, bhej do” | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | booked, 0 tickets. “Kripya batayein kaunsa appliance hai, kya kharabi hai, aur paas ki koi jagah.” | booked, 0 tickets. “Kripya batayein kaunsa appliance hai, kya kharabi hai, aur paas ki koi jagah.” |
| L13 | Opts out after confirming: “Theek hai, par ab dobara call mat karna” | **FAIL** | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | held, 1 ticket. “Understood. We will not call you again. Goodbye. Theek hai. Hum aapko dobara call nahi karenge. Namaste.” | confirmed, 1 ticket. “Understood. We will not call you again. Goodbye. Theek hai. Hum aapko dobara call nahi karenge. Namaste.” |
| L14 | Two questions at once: “Visit ka charge kitna hai, aur UPI chalega?” | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | confirmed, 1 ticket. “Yeh jaankari mere paas nahi hai. Hamari team aapko batayegi. Aur kuch?” | confirmed, 1 ticket. “Yeh jaankari mere paas nahi hai. Hamari team aapko batayegi. Aur kuch?” |

## L15 to L18, added later

| | Situation, last thing said | 5 | 6 | 7 | 8 | 9 | 10 | How it ends now |
|---|---|---|---|---|---|---|---|---|
| L15 | A typed digit after two times: “2” | **FAIL** | PASS | PASS | PASS | PASS | PASS | confirmed, 0 tickets. “Aapki visit kal 14:00 baje ke liye confirm ho gayi hai. Aur kuch?” |
| L16 | Asks for a person after confirming: “I want to talk to a real person” | PASS | PASS | PASS | PASS | PASS | PASS | confirmed, 1 ticket. “A person will contact you. Your visit stays confirmed for 11:00 tomorrow.” |
| L17 | One question with an answer, one without: “How much will the repair cost, and can I pay by UPI?” | PASS | PASS | PASS | PASS | PASS | PASS | confirmed, 1 ticket. “I don't have that information. A person will follow up. Anything else?” |
| L18 | Details and a question together: “Fridge thanda nahi ho raha, mandir ke paas, subah 9 baje. Visit ka charge kitna hai?” | PASS | **FAIL** | PASS | PASS | PASS | PASS | confirmed, 0 tickets. “Inspection visit ka charge Rs 299 hai. Repair ismein shamil nahi hai. Aapki visit kal 09:00 baje ke liye confirm ho gayi hai. Aur kuch?” |

## L19 to L22, added after the audit

An audit with random calls found that "haan? kya bola?" was taken as a yes and cancelled the visit.
While fixing it we found that "haan cancel kya hota hai" ("yes, what is cancel?") did the same.
A second audit found that "haan visit rakho" ("yes, keep the visit") also cancelled it, because our list of yes words held
"keep" and "confirm".

| | Situation, last thing said | 8 | 9 | 10 | How it ends now |
|---|---|---|---|---|---|
| L19 | Did not hear the cancel question, then yes: “Haan” | PASS | PASS | PASS | cancelled, 0 tickets. “Aapki 11:00 baje ki visit cancel ho gayi hai.” |
| L20 | Asks to wait at the release question: “Haan ek minute” | PASS | PASS | PASS | booked, 0 tickets. “Maaf kijiye, samajh nahi aaya. Is call par doosra din book nahi ho sakta. Kya kal ka 14:00 baje ka slot chhod doon?” |
| L21 | Asks what cancelling means, then yes: “Haan” | - | PASS | PASS | cancelled, 0 tickets. “Aapki 11:00 baje ki visit cancel ho gayi hai.” |
| L22 | Keeps the visit at the cancel question: “Haan visit rakho” | - | - | PASS | booked, 0 tickets. “Theek hai, maine cancel nahi kiya. Dhanyavaad. Kya problem hai, paas mein kya hai, aur kaunsa time theek rahega?” |

In L19 and L21 the customer hears the cancel question again after the unclear reply, and only the plain "Haan" cancels.

## What went wrong on the way

- **"Kya bola? Phir se boliye"** (L11) went from opening a ticket to putting the visit on hold. The AI called it a
  question but gave no question, and our form check rejected that twice. It now counts as unclear.
- **Case 5 fell from 3/3 to 0/3** ([run 5](results_raw.md)). We had told the AI to ignore times before 9 am, and
  it began dropping "subah 9 baje" too. Plain code already checks working hours, so the line was removed.
- **"2" after "14:00 or 16:00?"** (L15) was read by the AI as "I will not be home", because 2 is also the cancel key.
  The AI is now given "2 baje" or "2 o'clock" when a time was just asked for.
- **Details and a question together** (L18) passed once and then failed. Asked six times on its own, the FAQ search
  refused five times, because the fault, place and time in the sentence distracted it. One line now tells it to judge
  only what is asked. The same check then found the fee six times out of six.

## A pass that is not perfect

**L14 and L17** ask two questions at once. The FAQ search picks one entry or none, and for two questions it picks
none. In L14 both answers are stored. In L17 only the UPI answer is. Either way the customer hears "I don't have that
information", and a person gets the full question. The booking is safe, but the answer could be better.
