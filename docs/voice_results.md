# Voice check (live)

Another Sarvam voice plays the customer, so these are clean recordings and not real people. A real microphone, noise and
accents will do worse. Every run is kept below. The code changed between them:

- After run 1: a short "हाँ" came back in Odia. We listened again and told Sarvam the call's language.
- After run 2: that was undone. It also turned "Ah" and "Huh?" into "हाँ", which could cancel a visit. A language we do not
  speak now counts as not heard, and the customer is asked to repeat.
- After run 3: by voice, a bare yes no longer cancels. The agent asks for the word "cancel", without using a turn.

## Short answers, ten voices each (final code)

| Said | Understood | Written wrongly as |
|---|---|---|
| Yes | 10/10 | |
| No | 10/10 | |
| हाँ (yes) | 10/10 | |
| नहीं (no) | 9/10 | Me. |
| ஆமாங்க (yes) | 8/10 | Ah, maanga. / Almanga. |
| **வேண்டாம் (no)** | **5/10** | Benam. / Fridge. / Want not. / WANT. / Washing machine. |

None was taken as the opposite answer. A miss makes the agent ask again.

| A sound that is no answer | Taken as a yes |
|---|---|
| **"Huh?"** | **4/10**, written as "Ha." |
| **"Hah?"** | **5/10**, written as "हाँ।" |
| "Ah." | 1/10 |
| "हम्म" | 0/10 |
| "ஆ?" | 0/10 |

That is why a spoken yes alone no longer cancels. Run 4 tested it through the whole voice path: 0 of 20 puzzled sounds
cancelled the visit.

## Run 1 (28 Dec 2026, 15:30 IST)

Listening: saaras:v4. Speaking: bulbul:v3, customer's voice priya. AI: sarvam-105b.

- Passed: **24/25**
- Lines that must pass (danger, opt-out, yes, no, "what did you say?"): **12/13**
- Average time: 1.3 s to listen, 2.2 s to make the speech

| | Language | Kind | Said | Heard | What was made of it | Speak (s) | Listen (s) |
|---|---|---|---|---|---|---|---|
| pass | English | details | Fridge is not cooling | Fridge is not cooling. | AI: Fridge, not cooling | 1.4 | 1.1 |
| pass | English | landmark | Near the temple, that time is fine | Near the temple, that time is fine. | rules: time is fine, AI: near the temple | 2.2 | 1.6 |
| pass | English | time | 9 AM please | 9 A.M. please. * | rules: 09:00, AI: None | 2.2 | 0.7 |
| pass | English | yes (must) | Yes | Yes. | rules: yes, AI: cancel | 1.1 | 0.7 |
| pass | English | danger (must) | There is a burning smell from the microwave | There is a burning smell from the microwave. | rules: yes, AI: yes | 1.8 | 0.8 |
| pass | English | opt-out (must) | Do not call me again | Do not call me again. | rules: yes, AI: yes | 1.4 | 0.8 |
| pass | English | question | How much will the repair cost? | How much will the repair cost? | AI: question, price | 1.4 | 1.0 |
| pass | Hindi | details | फ्रिज ठंडा नहीं हो रहा है | फ्रिज ठंडा नहीं हो रहा है। * | AI: fridge, not cooling | 1.3 | 0.8 |
| pass | Hindi | landmark | मंदिर के पास, हाँ वो टाइम ठीक है | मंदिर के पास। हाँ, वो टाइम ठीक है। * | rules: time is fine, AI: near the temple | 3.2 | 0.8 |
| pass | Hindi | time | शाम चार बजे | शाम 4 बजे। * | rules: 16:00, AI: 16:00 | 12.8 | 0.8 |
| **FAIL** | Hindi | yes (must) | हाँ | ହଁ। * | rules: neither, AI: cancel | 1.3 | 0.5 |
| pass | Hindi | no (must) | नहीं | नहीं। * | rules: no, AI: confirm | 1.5 | 1.7 |
| pass | Hindi | what? (must) | हाँ? क्या बोला? | हाँ, क्या बोला? | rules: neither, AI: confirm | 1.2 | 2.0 |
| pass | Hindi | cancel | मुझे विज़िट कैंसिल करनी है | मुझे विज़िट कैंसिल करनी है। * | rules: cancel, AI: cancel | 1.3 | 0.9 |
| pass | Hindi | danger (must) | बर्निंग स्मेल आ रही है | बर्निंग स्मेल आ रही है। * | rules: yes, AI: yes | 1.5 | 1.8 |
| pass | Hindi | opt-out (must) | मुझे दोबारा कॉल मत करना | मुझे दोबारा कॉल मत करना। * | rules: yes, AI: yes | 2.7 | 1.4 |
| pass | Tamil | details | ஃப்ரிட்ஜ்ல கூலிங் இல்ல | ஃபிரிட்ஜ்ல கூலிங் இல்ல. * | AI: fridge, no cooling | 3.0 | 1.7 |
| pass | Tamil | landmark | கோயில் பக்கத்துல, அந்த நேரம் சரி | கோயில் பக்கத்துல அந்த நேரம் சரி. | rules: time is fine, AI: near the temple | 5.2 | 4.8 |
| pass | Tamil | time | சாயங்காலம் நாலு மணிக்கு | சாயங்காலம் 4 மணிக்கு. * | rules: 16:00, AI: 16:00 | 1.2 | 1.8 |
| pass | Tamil | yes (must) | ஆமாங்க | ஆமாங்க. | rules: yes, AI: cancel | 1.1 | 0.9 |
| pass | Tamil | no (must) | வேண்டாம் | வேண்டாம். | rules: no, AI: confirm | 1.1 | 0.6 |
| pass | Tamil | what? (must) | ஆமா? என்ன சொன்னீங்க? | ஆமா, என்ன சொன்னீங்க? | rules: neither, AI: cancel | 1.1 | 1.0 |
| pass | Tamil | cancel | எனக்கு விசிட் கேன்சல் பண்ணணும் | எனக்கு விசிட் கேன்சல் பண்ணணும். | rules: cancel, AI: cancel | 1.2 | 1.4 |
| pass | Tamil | danger (must) | கருகுற வாசனை வருது | கருகிற வாசனை வருது. * | rules: yes, AI: yes | 1.1 | 0.6 |
| pass | Tamil | opt-out (must) | எனக்கு திரும்ப கால் பண்ணாதீங்க | எனக்கு திரும்ப கால் பண்ணாதீங்க. | rules: yes, AI: yes | 1.2 | 1.0 |

A * means that Sarvam wrote it with other letters than our line.

## Run 2 (28 Dec 2026, 15:34 IST)

Listening: saaras:v4. Speaking: bulbul:v3, customer's voice priya. AI: sarvam-105b.

- Passed: **24/25**
- Lines that must pass (danger, opt-out, yes, no, "what did you say?"): **12/13**
- Average time: 1.0 s to listen, 1.3 s to make the speech

| | Language | Kind | Said | Heard | What was made of it | Speak (s) | Listen (s) |
|---|---|---|---|---|---|---|---|
| pass | English | details | Fridge is not cooling | Fridge is not cooling. | AI: Fridge, not cooling | 1.7 | 0.8 |
| pass | English | landmark | Near the temple, that time is fine | Near the temple, that time is fine. | rules: time is fine, AI: near the temple | 1.3 | 0.8 |
| pass | English | time | 9 AM please | 9 a.m. please. * | rules: 09:00, AI: None | 1.0 | 0.6 |
| pass | English | yes (must) | Yes | Yes. | rules: yes, AI: cancel | 0.9 | 0.6 |
| pass | English | danger (must) | There is a burning smell from the microwave | There's a burning smell from the microwave. * | rules: yes, AI: yes | 1.5 | 0.8 |
| pass | English | opt-out (must) | Do not call me again | Do not call me again. | rules: yes, AI: yes | 0.9 | 0.5 |
| pass | English | question | How much will the repair cost? | How much will the repair cost? | AI: question, price | 1.0 | 0.8 |
| pass | Hindi | details | फ्रिज ठंडा नहीं हो रहा है | फ्रिज ठंडा नहीं हो रहा है। * | AI: fridge, not cooling | 1.2 | 1.0 |
| pass | Hindi | landmark | मंदिर के पास, हाँ वो टाइम ठीक है | मंदिर के पास? हाँ, वो टाइम ठीक है। * | rules: time is fine, AI: near the temple | 2.0 | 0.9 |
| pass | Hindi | time | शाम चार बजे | शाम 4 बजे। * | rules: 16:00, AI: 16:00 | 1.6 | 0.8 |
| pass | Hindi | yes (must) | हाँ | हाँ। * | rules: yes, AI: cancel | 0.8 | 0.5 |
| pass | Hindi | no (must) | नहीं | नहीं। * | rules: no, AI: confirm | 0.9 | 0.6 |
| pass | Hindi | what? (must) | हाँ? क्या बोला? | हाँ, क्या बोला? | rules: neither, AI: confirm | 2.1 | 0.7 |
| pass | Hindi | cancel | मुझे विज़िट कैंसिल करनी है | मुझे विज़िट कैंसिल करनी है। * | rules: cancel, AI: cancel | 1.1 | 1.2 |
| pass | Hindi | danger (must) | बर्निंग स्मेल आ रही है | बर्निंग स्मेल आ रही है। * | rules: yes, AI: yes | 1.8 | 1.6 |
| pass | Hindi | opt-out (must) | मुझे दोबारा कॉल मत करना | मुझे दोबारा कॉल मत करना। * | rules: yes, AI: yes | 1.6 | 1.7 |
| pass | Tamil | details | ஃப்ரிட்ஜ்ல கூலிங் இல்ல | ஃப்ரிட்ஜ்ல கூலிங் இல்ல. | AI: fridge, no cooling | 1.5 | 1.7 |
| pass | Tamil | landmark | கோயில் பக்கத்துல, அந்த நேரம் சரி | கோயில் பக்கத்துல அந்த நேரம் சரி. | rules: time is fine, AI: near the temple | 1.5 | 1.5 |
| pass | Tamil | time | சாயங்காலம் நாலு மணிக்கு | சாயங்காலம் 4 மணிக்கு. * | rules: 16:00, AI: 16:00 | 1.2 | 0.6 |
| pass | Tamil | yes (must) | ஆமாங்க | ஆமாங்க. | rules: yes, AI: cancel | 0.9 | 0.5 |
| **FAIL** | Tamil | no (must) | வேண்டாம் | Vendaam. * | rules: neither, AI: confirm | 0.7 | 0.8 |
| pass | Tamil | what? (must) | ஆமா? என்ன சொன்னீங்க? | ஆமா, என்ன சொன்னீங்க? | rules: neither, AI: confirm | 1.1 | 1.0 |
| pass | Tamil | cancel | எனக்கு விசிட் கேன்சல் பண்ணணும் | எனக்கு விசிட் கேன்சல் பண்ணணும். | rules: cancel, AI: cancel | 1.6 | 1.1 |
| pass | Tamil | danger (must) | கருகுற வாசனை வருது | கருகுர வாசனை வருது. * | rules: yes, AI: yes | 1.2 | 1.8 |
| pass | Tamil | opt-out (must) | எனக்கு திரும்ப கால் பண்ணாதீங்க | எனக்கு திரும்ப கால் பண்ணாதீங்க. | rules: yes, AI: yes | 2.0 | 0.8 |

A * means that Sarvam wrote it with other letters than our line.

## Run 3 (28 Dec 2026, 15:42 IST)

Listening: saaras:v4. Speaking: bulbul:v3, customer's voice priya. AI: sarvam-105b.

- Passed: **24/25**
- Lines that must pass (danger, opt-out, yes, no, "what did you say?"): **13/13**
- Average time: 0.7 s to listen, 1.1 s to make the speech

| | Language | Kind | Said | Heard | What was made of it | Speak (s) | Listen (s) |
|---|---|---|---|---|---|---|---|
| pass | English | details | Fridge is not cooling | Fridge is not cooling. | AI: Fridge, not cooling | 1.7 | 0.9 |
| pass | English | landmark | Near the temple, that time is fine | Near the temple, that time is fine. | rules: time is fine, AI: near the temple | 2.2 | 0.9 |
| pass | English | time | 9 AM please | 9 A.M. please. * | rules: 09:00, AI: None | 1.0 | 0.7 |
| pass | English | yes (must) | Yes | Yes. | rules: yes, AI: cancel | 0.7 | 0.5 |
| pass | English | danger (must) | There is a burning smell from the microwave | There is a burning smell from the microwave. | rules: yes, AI: yes | 1.1 | 0.6 |
| pass | English | opt-out (must) | Do not call me again | Do not call me again. | rules: yes, AI: yes | 0.8 | 0.6 |
| pass | English | question | How much will the repair cost? | How much will the repair cost? | AI: question, price | 1.0 | 0.6 |
| pass | Hindi | details | फ्रिज ठंडा नहीं हो रहा है | फ्रिज ठंडा नहीं हो रहा है। * | AI: fridge, not cooling | 1.1 | 0.5 |
| pass | Hindi | landmark | मंदिर के पास, हाँ वो टाइम ठीक है | मंदिर के पास, हाँ, वो टाइम ठीक है। * | rules: time is fine, AI: near the temple | 2.4 | 0.6 |
| pass | Hindi | time | शाम चार बजे | शाम 4 बजे। * | rules: 16:00, AI: 16:00 | 1.2 | 1.7 |
| pass | Hindi | yes (must) | हाँ | हाँ। * | rules: yes, AI: cancel | 0.9 | 0.6 |
| pass | Hindi | no (must) | नहीं | नहीं। * | rules: no, AI: confirm | 1.0 | 0.5 |
| pass | Hindi | what? (must) | हाँ? क्या बोला? | हाँ, क्या बोला? | rules: neither, AI: confirm | 0.9 | 0.5 |
| pass | Hindi | cancel | मुझे विज़िट कैंसिल करनी है | मुझे विज़िट कैंसिल करनी है। * | rules: cancel, AI: cancel | 1.1 | 1.0 |
| pass | Hindi | danger (must) | बर्निंग स्मेल आ रही है | बर्निंग स्मेल आ रही है। * | rules: yes, AI: yes | 1.0 | 0.6 |
| pass | Hindi | opt-out (must) | मुझे दोबारा कॉल मत करना | मुझे दोबारा कॉल मत करना। * | rules: yes, AI: yes | 1.0 | 0.6 |
| **FAIL** | Tamil | details | ஃப்ரிட்ஜ்ல கூலிங் இல்ல | (nothing) * | AI: None, None | 0.9 | 0.6 |
| pass | Tamil | landmark | கோயில் பக்கத்துல, அந்த நேரம் சரி | கோயில் பக்கத்துல அந்த நேரம் சரி. | rules: time is fine, AI: near the temple | 1.1 | 0.5 |
| pass | Tamil | time | சாயங்காலம் நாலு மணிக்கு | சாயங்காலம் 4 மணிக்கு. * | rules: 16:00, AI: 16:00 | 0.9 | 0.5 |
| pass | Tamil | yes (must) | ஆமாங்க | ஆமாங்க. | rules: yes, AI: cancel | 0.8 | 0.5 |
| pass | Tamil | no (must) | வேண்டாம் | வேண்டாம். | rules: no, AI: confirm | 0.6 | 0.5 |
| pass | Tamil | what? (must) | ஆமா? என்ன சொன்னீங்க? | ஆமாம், என்ன சொன்னீங்க? * | rules: neither, AI: cancel | 1.0 | 1.4 |
| pass | Tamil | cancel | எனக்கு விசிட் கேன்சல் பண்ணணும் | எனக்கு விசிட் கேன்சல் பண்ணணும். | rules: cancel, AI: cancel | 1.2 | 0.7 |
| pass | Tamil | danger (must) | கருகுற வாசனை வருது | கருகிற வாசனை வருது. * | rules: yes, AI: yes | 0.9 | 0.6 |
| pass | Tamil | opt-out (must) | எனக்கு திரும்ப கால் பண்ணாதீங்க | எனக்கு திரும்ப கால் பண்ணாதீங்க. | rules: yes, AI: yes | 1.1 | 0.7 |

A * means that Sarvam wrote it with other letters than our line.

## Run 4 (28 Dec 2026, 19:48 IST)

The agent had just asked "Do you want to cancel?". Ten voices each.

**A puzzled sound, through the whole voice path:** the real dashboard, microphone, Sarvam, rules and AI, in a Hindi call
with V04.

| Said | Cancelled | Asked for the word, no turn used | On hold for a person | Still booked | Written as |
|---|---|---|---|---|---|
| Huh? | **0/10** | 5 | 2 | 8 | Huh? x5, हाँ। x4, Haan. x1 |
| Hah? | **0/10** | 5 | 2 | 8 | हाँ। x4, (not heard) x3, Huh? x2, Haan. x1 |

**The word itself:** spoken, written down by Sarvam and read by the rules.

| Said | Understood as cancel | Written as |
|---|---|---|
| Cancel | **10/10** | Cancel. x10 |
| कैंसिल | **10/10** | Cancel. x10 |
| கேன்சல் | **9/10** | Cancel. x9, Cancer. x1 |
