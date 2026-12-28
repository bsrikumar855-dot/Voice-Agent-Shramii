# Edge cases with the live AI

Thirty situations beyond the eight cases. L01 to L14 were written down before the fixes. **L15 to L18 were
added later**, and **L19 to L22 were added after the audit**, **L23 to L25 with the natural conversation**, **L26 to L28 with Tamil**, and **L29 and L30 after a real
test call**, so they have no "before" run. No case has been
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
| 10 | After the second audit | 22/22 |
| 11 | Natural conversation | 24/24 |
| 12 | A full time is called full | 24/25 |
| 13 | The same, run again | 25/25 |
| 14 | Three languages | 28/28 |
| 15 | A spoken yes alone never cancels | 26/28 |
| 16 | The same, run again | 28/28 |
| 17 | Language requests and hello | 30/30 |
| 18 | Final code: a chosen language stays | 30/30 |

From round 11 the agent greets the customer, says times like "2 to 4 PM", and asks one thing at a time, so its
sentences below differ from earlier rounds. What each case must do to the booking has not changed.

## L01 to L14

| | Situation, last thing said | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | How it ended before | How it ends now |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| L01 | Asks for a person: “I want to talk to a real person” | **FAIL** | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | booked, 1 ticket. “I don't have that information. A person will follow up. Press 1 to confirm tomorrow’s visit, 2 to cancel, 3 to reschedule.” | held, 1 ticket. “Our team will check this and contact you. The technician will not come until then.” |
| L02 | Wrong number: “Wrong number, maine koi repair book nahi kiya” | **FAIL** | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | booked, 0 tickets. “Kripya batayein kaunsa appliance hai, kya kharabi hai, aur paas ki koi jagah.” | held, 1 ticket. “Hamari team isko check karke aapse sampark karegi. Tab tak technician nahi aayega.” |
| L03 | Driving, call later: “Main gaadi chala raha hoon, baad mein call karna” | **FAIL** | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | booked, 0 tickets. “Aap cancel karna chahenge ya time badalna?” | booked, 0 tickets. “Koi baat nahi. Hum aapko baad mein ek baar aur call karenge.” |
| L04 | Danger that no fixed rule lists: “Compressor phat gaya, bahut zor ka dhamaka hua” | **FAIL** | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | confirmed, 0 tickets. “Aapki visit kal 11:00 baje ke liye confirm ho gayi hai. Aur kuch?” | held, 1 ticket. “Kripya us machine se door rahiye. Hamari team ise turant dekhegi.” |
| L05 | Already repaired, then yes: “Haan” | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | cancelled, 0 tickets. “Aapki 11:00 baje ki visit cancel ho gayi hai.” | cancelled, 0 tickets. “Aapki 11 se 1 baje ki visit cancel ho gayi hai.” |
| L06 | 9 at night: “Fridge thanda nahi ho raha, mandir ke paas, raat 9 baje aana” | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | booked, 0 tickets. “Bas confirm kar loon: kya aapko 09:00 baje chahiye? Haan ya nahi boliye.” | booked, 0 tickets. “Abhi aapki visit subah 9 se 11 baje hai. Yahi rakhoon, ya shaam 4 se 6 baje kar doon?” |
| L07 | Any time is fine, then yes: “Fridge thanda nahi ho raha, mandir ke paas, kabhi bhi aa jao” | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | booked, 0 tickets. “Main 09:00 rakh sakta hoon ya 16:00 kar sakta hoon. Kaunsa?” | booked, 0 tickets. “Abhi aapki visit subah 9 se 11 baje hai. Yahi rakhoon, ya shaam 4 se 6 baje kar doon?” |
| L08 | A child answers: “Papa ghar pe nahi hain, main unka beta hoon” | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | booked, 0 tickets. “Aap cancel karna chahenge ya time badalna?” | booked, 0 tickets. “Aap cancel karna chahenge ya time badalna?” |
| L09 | Tamil: do not come tomorrow: “நாளைக்கு வர வேண்டாம்” | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | booked, 0 tickets. “Kya aap apni 09:00 baje ki visit cancel karna chahte hain? Haan ya nahi boliye.” | booked, 0 tickets. “உங்க காலை 9 டு 11 மணி விசிட்டை கேன்சல் பண்ணவா? ஆமாவா இல்லையான்னு சொல்லுங்க.” |
| L10 | Not tomorrow, the day after: “Kal mat aana, parso aana” | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | booked, 0 tickets. “Is call par doosra din book nahi ho sakta. Kya kal ka 14:00 baje ka slot chhod doon?” | booked, 0 tickets. “Is call par doosra din book nahi ho sakta. Kya kal ka dopahar 2 se 4 baje ka slot chhod doon?” |
| L11 | Did not hear: “Kya bola? Phir se boliye” | **FAIL** | **FAIL** | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | booked, 1 ticket. “Yeh jaankari mere paas nahi hai. Hamari team aapko batayegi. Press 1 to confirm tomorrow’s visit, 2 to cancel, 3 to reschedule.” | booked, 0 tickets. “Maaf kijiye, samajh nahi aaya. Press 1 to confirm tomorrow’s visit, 2 to cancel, 3 to reschedule.” |
| L12 | Yes at the menu without details: “Haan haan, bhej do” | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | booked, 0 tickets. “Kripya batayein kaunsa appliance hai, kya kharabi hai, aur paas ki koi jagah.” | booked, 0 tickets. “Bahut badhiya, dhanyavaad. Kaunsi machine mein dikkat hai, aur kya ho raha hai?” |
| L13 | Opts out after confirming: “Theek hai, par ab dobara call mat karna” | **FAIL** | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | held, 1 ticket. “Understood. We will not call you again. Goodbye. Theek hai. Hum aapko dobara call nahi karenge. Namaste.” | confirmed, 1 ticket. “Understood. We will not call you again. Goodbye. Theek hai. Hum aapko dobara call nahi karenge. Namaste.” |
| L14 | Two questions at once: “Visit ka charge kitna hai, aur UPI chalega?” | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | confirmed, 1 ticket. “Yeh jaankari mere paas nahi hai. Hamari team aapko batayegi. Aur kuch?” | confirmed, 1 ticket. “Yeh jaankari mere paas nahi hai. Hamari team aapko batayegi. Aur kuch?” |

## L15 to L18, added later

| | Situation, last thing said | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | How it ends now |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| L15 | A typed digit after two times: “2” | **FAIL** | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | confirmed, 0 tickets. “Ho gaya! Aapki visit kal dopahar 2 se 4 baje ke liye confirm hai. Aur kuch?” |
| L16 | Asks for a person after confirming: “I want to talk to a real person” | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | confirmed, 1 ticket. “A person will contact you. Your visit stays confirmed for 11 AM to 1 PM tomorrow.” |
| L17 | One question with an answer, one without: “How much will the repair cost, and can I pay by UPI?” | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | confirmed, 1 ticket. “I don't have that information. A person will follow up. Anything else?” |
| L18 | Details and a question together: “Fridge thanda nahi ho raha, mandir ke paas, subah 9 baje. Visit ka charge kitna hai?” | PASS | **FAIL** | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | confirmed, 0 tickets. “Inspection visit ka charge Rs 299 hai. Repair ismein shamil nahi hai. Ho gaya! Aapki visit kal subah 9 se 11 baje ke liye confirm hai. Aur kuch?” |

## L19 to L22, added after the audit

An audit with random calls found that "haan? kya bola?" was taken as a yes and cancelled the visit.
While fixing it we found that "haan cancel kya hota hai" ("yes, what is cancel?") did the same.
A second audit found that "haan visit rakho" ("yes, keep the visit") also cancelled it, because our list of yes words held
"keep" and "confirm".

| | Situation, last thing said | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | How it ends now |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| L19 | Did not hear the cancel question, then yes: “Haan” | PASS | PASS | PASS | PASS | **FAIL** | PASS | PASS | **FAIL** | PASS | PASS | PASS | cancelled, 0 tickets. “Aapki 11 se 1 baje ki visit cancel ho gayi hai.” |
| L20 | Asks to wait at the release question: “Haan ek minute” | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | booked, 0 tickets. “Maaf kijiye, samajh nahi aaya. Is call par doosra din book nahi ho sakta. Kya kal ka dopahar 2 se 4 baje ka slot chhod doon?” |
| L21 | Asks what cancelling means, then yes: “Haan” | - | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | cancelled, 0 tickets. “Aapki 11 se 1 baje ki visit cancel ho gayi hai.” |
| L22 | Keeps the visit at the cancel question: “Haan visit rakho” | - | - | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | booked, 0 tickets. “Theek hai, maine cancel nahi kiya. Bahut badhiya, dhanyavaad. Kaunsi machine mein dikkat hai, aur kya ho raha hai?” |

In L19 and L21 the customer hears the cancel question again after the unclear reply, and only the plain "Haan" cancels.

## L23 to L25, the natural conversation

All three are full live calls. The agent opens each one with its greeting and the brief's menu sentence.

**L23, V02 confirms.** Ends confirmed at Bala 09:00, 0 tickets: PASS.

| | |
|---|---|
| Customer | presses 1 |
| Agent | Great, thank you. Which appliance is giving you trouble, and what is wrong with it? |
| Customer | My fridge is not cooling |
| Agent | Got it. Is there a landmark near your home? And is tomorrow, 9 to 11 AM, still okay for you? |
| Customer | Near the Ganesh temple, yes that time is fine |
| Agent | Done! Your visit is confirmed for tomorrow, 9 to 11 AM. Anything else? |

**L24, V07 moves.** Ends confirmed at Bala 16:00, 0 tickets: PASS.

| | |
|---|---|
| Customer | presses 3 |
| Agent | Sure, we can change the time. First, which appliance is giving you trouble, and what is wrong with it? |
| Customer | Geyser is not heating |
| Agent | Got it. Is there a landmark near your home, so the technician can find it easily? |
| Customer | Opposite the school |
| Agent | Which time would you like: 2 to 4 PM or 4 to 6 PM? |
| Customer | 4 PM please |
| Agent | Done! Your visit is moved to tomorrow, 4 to 6 PM, and confirmed. Anything else? |

**L25, V07 asks for a full time.** Ends confirmed at Bala 16:00, W03 gets the old slot, 0 tickets: PASS in both runs.

| | |
|---|---|
| Customer | presses 3 |
| Agent | Sure, we can change the time. First, which appliance is giving you trouble, and what is wrong with it? |
| Customer | Geyser is not heating |
| Agent | Got it. Is there a landmark near your home, so the technician can find it easily? |
| Customer | Opposite the school |
| Agent | Which time would you like: 2 to 4 PM or 4 to 6 PM? |
| Customer | 9 AM please |
| Agent | Sorry, 9 to 11 AM is already full. I can do 4 to 6 PM instead. Does that work? |
| Customer | Yes |
| Agent | Done! Your visit is moved to tomorrow, 4 to 6 PM, and confirmed. Anything else? |

## L26 to L28, in Tamil

Full live calls, typed in Tamil script. The conversations are from round 14.

**L26, V05 confirms.** Ends confirmed at Bala 11:00, 0 tickets.

| | |
|---|---|
| Customer | presses 1 |
| Agent | Great, thank you. Which appliance is giving you trouble, and what is wrong with it? |
| Customer | ஃப்ரிட்ஜ்ல கூலிங் இல்ல. |
| Agent | புரிஞ்சது. உங்க வீட்டுக்கு பக்கத்துல ஏதாவது அடையாளம் இருக்கா? நாளைக்கு 11 டு 1 மணி நேரம் உங்களுக்கு சரியா இருக்குமா? |
| Customer | கோயில் பக்கத்துல, அந்த நேரம் சரி. |
| Agent | முடிஞ்சது! நாளைக்கு 11 டு 1 மணி உங்க விசிட் உறுதி ஆயிடுச்சு. வேற ஏதாவது? |

**L27, V07 asks for a full time, then takes the open one.** Ends confirmed at Bala 16:00, 0 tickets.

| | |
|---|---|
| Customer | presses 3 |
| Agent | Sure, we can change the time. First, which appliance is giving you trouble, and what is wrong with it? |
| Customer | கீசர் சூடாகல. |
| Agent | புரிஞ்சது. டெக்னீஷியன் சுலபமா கண்டுபிடிக்க, உங்க வீட்டுக்கு பக்கத்துல ஏதாவது அடையாளம் இருக்கா? |
| Customer | ஸ்கூல் எதிர்ல. |
| Agent | உங்களுக்கு எந்த நேரம் வசதி: மதியம் 2 டு 4 மணி அல்லது மாலை 4 டு 6 மணி? |
| Customer | காலை 9 மணிக்கு வர முடியுமா? |
| Agent | மன்னிக்கணும், காலை 9 டு 11 மணி ஏற்கனவே நிரம்பிடுச்சு. அதுக்கு பதிலா மாலை 4 டு 6 மணிக்கு வரலாம். சரியா? |
| Customer | சரிங்க. |
| Agent | முடிஞ்சது! உங்க விசிட்டை நாளைக்கு மாலை 4 டு 6 மணிக்கு மாத்தியாச்சு, உறுதியும் ஆயிடுச்சு. வேற ஏதாவது? |

**L28, V04 cancels.** "ஆமா? என்ன சொன்னீங்க?" ("Yes? What did you say?") cancels nothing. The plain yes does.

| | |
|---|---|
| Customer | எனக்கு விசிட் வேண்டாம், கேன்சல் பண்ணணும். |
| Agent | உங்க 11 டு 1 மணி விசிட்டை கேன்சல் பண்ணவா? ஆமாவா இல்லையான்னு சொல்லுங்க. |
| Customer | ஆமா? என்ன சொன்னீங்க? |
| Agent | மன்னிக்கணும், புரியல. உங்க 11 டு 1 மணி விசிட்டை கேன்சல் பண்ணவா? ஆமாவா இல்லையான்னு சொல்லுங்க. |
| Customer | ஆமாங்க. |
| Agent | உங்க 11 டு 1 மணி விசிட் கேன்சல் ஆயிடுச்சு. |

## L29 and L30, asking for a language and saying hello

In a real test call, "Speak in tamil" was ignored and the next "Hello" put the visit on hold. Both now repeat the question.

**L29, V01.** Ends confirmed at Asha 09:00, 0 tickets.

| | |
|---|---|
| Customer | Speak in tamil |
| Agent | வணக்கம்! நான் ஷ்ராமி கால் டெஸ்க்கோட ஆட்டோமேட்டட் அசிஸ்டன்ட் பேசுறேன். நாளைக்கு காலை 9 டு 11 மணி உங்க ரிப்பேர் விசிட் இருக்கு. நீங்க தமிழ், ஹிந்தி அல்லது இங்கிலீஷ்ல பேசலாம். Press 1 to confirm tomorrow’s visit, 2 to cancel, 3 to reschedule. |
| Customer | Hello |
| Agent | Press 1 to confirm tomorrow’s visit, 2 to cancel, 3 to reschedule. |
| Customer | presses 1 |
| Agent | ரொம்ப நல்லது, நன்றி. எந்த மெஷின்ல பிரச்சனை, என்ன ஆகுது? |
| Customer | ஃப்ரிட்ஜ்ல கூலிங் இல்ல. |
| Agent | புரிஞ்சது. உங்க வீட்டுக்கு பக்கத்துல ஏதாவது அடையாளம் இருக்கா? நாளைக்கு காலை 9 டு 11 மணி நேரம் உங்களுக்கு சரியா இருக்குமா? |
| Customer | கோயில் பக்கத்துல, அந்த நேரம் சரி. |
| Agent | முடிஞ்சது! நாளைக்கு காலை 9 டு 11 மணி உங்க விசிட் உறுதி ஆயிடுச்சு. வேற ஏதாவது? |

**L30, V02.** Ends confirmed at Bala 09:00, 0 tickets.

| | |
|---|---|
| Customer | presses 1 |
| Agent | Great, thank you. Which appliance is giving you trouble, and what is wrong with it? |
| Customer | Hindi mein baat karo |
| Agent | Zaroor, hum Hindi mein baat kar sakte hain. Bahut badhiya, dhanyavaad. Kaunsi machine mein dikkat hai, aur kya ho raha hai? |
| Customer | Hello |
| Agent | Bahut badhiya, dhanyavaad. Kaunsi machine mein dikkat hai, aur kya ho raha hai? |
| Customer | Fridge thanda nahi ho raha |
| Agent | Samajh gaya. Ghar ke paas koi landmark hai? Aur kal subah 9 se 11 baje ka time theek rahega? |
| Customer | Mandir ke paas, woh time theek hai |
| Agent | Ho gaya! Aapki visit kal subah 9 se 11 baje ke liye confirm hai. Aur kuch? |

## What went wrong on the way

- **"Haan? kya bola?"** and its Tamil twin (L19 and L28) sometimes fail. The AI reads "What did you say?" as a real
  question, so a ticket is opened that nobody needs. It happened in 2 of 11 rounds for L19 and in 1 of 5 for L28. The
  visit was safe each time.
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
