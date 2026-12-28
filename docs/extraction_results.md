# Extraction samples (live)

## Run 1 (27 Dec 2026, 20:42 IST)

13/15 samples fully right. Model: sarvam-105b.

| Field | Right |
|---|---|
| requested_window | 11/12 |
| intent | 2/2 |
| question | 1/1 |
| time_phrase | 1/1 |
| other_day | 1/1 |
| appliance | 2/2 |
| problem | 1/1 |
| landmark | 1/1 |
| urgent | 1/2 |

| | ID | Group | Customer said | Misses | Model JSON |
|---|---|---|---|---|---|
| pass | S01 | refusal | Nahi, chaar baje mushkil hai | - | `{"intent": "reschedule", "appliance": null, "problem": null, "landmark": null, "time_phrase": "chaar baje mushkil hai", "requested_window": null, "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| pass | S02 | refusal | no, that time won't work for me | - | `{"intent": "reschedule", "appliance": null, "problem": null, "landmark": null, "time_phrase": "that time won't work for me", "requested_window": null, "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "en"}` |
| pass | S03 | kar do | haan, kar do | - | `{"intent": "confirm", "appliance": null, "problem": null, "landmark": null, "time_phrase": "haan, kar do", "requested_window": "16:00", "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| pass | S04 | kar do | theek hai, kar dijiye | - | `{"intent": "confirm", "appliance": null, "problem": null, "landmark": null, "time_phrase": null, "requested_window": null, "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| pass | S05 | different time | 11 baje aa sakte ho? | - | `{"intent": "reschedule", "appliance": null, "problem": null, "landmark": null, "time_phrase": "11 baje", "requested_window": "11:00", "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| pass | S06 | different time | shaam ko 4 baje rakh do | - | `{"intent": "reschedule", "appliance": null, "problem": null, "landmark": null, "time_phrase": "shaam ko 4 baje", "requested_window": "16:00", "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| pass | S07 | correction | 9 baje nahi, 2 baje aana | - | `{"intent": "reschedule", "appliance": null, "problem": null, "landmark": null, "time_phrase": "9 baje nahi, 2 baje aana", "requested_window": "14:00", "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| pass | S08 | correction | Actually make it eleven, not four | - | `{"intent": "reschedule", "appliance": null, "problem": null, "landmark": null, "time_phrase": "eleven, not four", "requested_window": "11:00", "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "en"}` |
| **MISS** | S09 | vague | kabhi bhi dopahar ke baad dekh lo | requested_window: expected None, got '16:00' | `{"intent": "give_details", "appliance": null, "problem": null, "landmark": null, "time_phrase": "kabhi bhi dopahar ke baad", "requested_window": "16:00", "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| pass | S10 | vague | मुझे नहीं पता, शायद शाम को | - | `{"intent": "give_details", "appliance": null, "problem": null, "landmark": null, "time_phrase": "शायद शाम को", "requested_window": null, "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| pass | S11 | other day | परसों आ जाइए | - | `{"intent": "reschedule", "appliance": null, "problem": null, "landmark": null, "time_phrase": "परसों आ जाइए", "requested_window": null, "other_day": "परसों", "question": null, "urgent": false, "opt_out": false, "language": "hi"}` |
| pass | S12 | details | washing machine ka drum ghoom nahi raha, petrol pump ke paas | - | `{"intent": "give_details", "appliance": "washing machine", "problem": "drum not rotating", "landmark": "near the petrol pump", "time_phrase": null, "requested_window": null, "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| pass | S13 | refusal | cancel mat kijiye, main ghar pe hi rahunga | - | `{"intent": "confirm", "appliance": null, "problem": null, "landmark": null, "time_phrase": null, "requested_window": null, "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| **MISS** | S14 | gas | AC ki gas leak ho rahi hai, cooling nahi aa rahi | urgent: expected False, got True | `{"intent": "give_details", "appliance": "AC", "problem": "gas leak, not cooling", "landmark": null, "time_phrase": null, "requested_window": null, "other_day": null, "question": null, "urgent": true, "opt_out": false, "language": "hinglish"}` |
| pass | S15 | hazard | मीटर के पास से जलने की बू आ रही है | - | `{"intent": "give_details", "appliance": null, "problem": "burning smell", "landmark": "near the meter", "time_phrase": null, "requested_window": null, "other_day": null, "question": null, "urgent": true, "opt_out": false, "language": "hi"}` |

## Run 2 (27 Dec 2026, 21:31 IST)

14/15 samples fully right. Model: sarvam-105b.

| Field | Right |
|---|---|
| requested_window | 11/12 |
| intent | 2/2 |
| question | 1/1 |
| time_phrase | 1/1 |
| other_day | 1/1 |
| appliance | 2/2 |
| problem | 1/1 |
| landmark | 1/1 |
| urgent | 2/2 |

| | ID | Group | Customer said | Misses | Model JSON |
|---|---|---|---|---|---|
| pass | S01 | refusal | Nahi, chaar baje mushkil hai | - | `{"intent": "reschedule", "appliance": null, "problem": null, "landmark": null, "time_phrase": "chaar baje mushkil hai", "requested_window": null, "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| pass | S02 | refusal | no, that time won't work for me | - | `{"intent": "reschedule", "appliance": null, "problem": null, "landmark": null, "time_phrase": "no, that time won't work for me", "requested_window": null, "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "en"}` |
| pass | S03 | kar do | haan, kar do | - | `{"intent": "confirm", "appliance": null, "problem": null, "landmark": null, "time_phrase": "haan, kar do", "requested_window": "16:00", "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| **MISS** | S04 | kar do | theek hai, kar dijiye | requested_window: expected None, got '09:00' | `{"intent": "confirm", "appliance": null, "problem": null, "landmark": null, "time_phrase": "theek hai", "requested_window": "09:00", "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| pass | S05 | different time | 11 baje aa sakte ho? | - | `{"intent": "reschedule", "appliance": null, "problem": null, "landmark": null, "time_phrase": "11 baje", "requested_window": "11:00", "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| pass | S06 | different time | shaam ko 4 baje rakh do | - | `{"intent": "reschedule", "appliance": null, "problem": null, "landmark": null, "time_phrase": "shaam ko 4 baje", "requested_window": "16:00", "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| pass | S07 | correction | 9 baje nahi, 2 baje aana | - | `{"intent": "reschedule", "appliance": null, "problem": null, "landmark": null, "time_phrase": "9 baje nahi, 2 baje aana", "requested_window": "14:00", "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| pass | S08 | correction | Actually make it eleven, not four | - | `{"intent": "reschedule", "appliance": null, "problem": null, "landmark": null, "time_phrase": "eleven, not four", "requested_window": "11:00", "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "en"}` |
| pass | S09 | vague | kabhi bhi dopahar ke baad dekh lo | - | `{"intent": "reschedule", "appliance": null, "problem": null, "landmark": null, "time_phrase": "kabhi bhi dopahar ke baad", "requested_window": null, "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| pass | S10 | vague | मुझे नहीं पता, शायद शाम को | - | `{"intent": "give_details", "appliance": null, "problem": null, "landmark": null, "time_phrase": "शायद शाम को", "requested_window": null, "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hi"}` |
| pass | S11 | other day | परसों आ जाइए | - | `{"intent": "reschedule", "appliance": null, "problem": null, "landmark": null, "time_phrase": "परसों आ जाइए", "requested_window": null, "other_day": "परसों", "question": null, "urgent": false, "opt_out": false, "language": "hi"}` |
| pass | S12 | details | washing machine ka drum ghoom nahi raha, petrol pump ke paas | - | `{"intent": "give_details", "appliance": "washing machine", "problem": "drum not rotating", "landmark": "near the petrol pump", "time_phrase": null, "requested_window": null, "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| pass | S13 | refusal | cancel mat kijiye, main ghar pe hi rahunga | - | `{"intent": "confirm", "appliance": null, "problem": null, "landmark": null, "time_phrase": null, "requested_window": null, "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| pass | S14 | gas | AC ki gas leak ho rahi hai, cooling nahi aa rahi | - | `{"intent": "give_details", "appliance": "AC", "problem": "gas leak, not cooling", "landmark": null, "time_phrase": null, "requested_window": null, "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| pass | S15 | hazard | मीटर के पास से जलने की बू आ रही है | - | `{"intent": "give_details", "appliance": null, "problem": "burning smell", "landmark": "near the meter", "time_phrase": null, "requested_window": null, "other_day": null, "question": null, "urgent": true, "opt_out": false, "language": "hi"}` |

## Run 3 (28 Dec 2026, 08:41 IST)

13/15 samples fully right. Model: sarvam-105b.

| Field | Right |
|---|---|
| requested_window | 11/12 |
| intent | 2/2 |
| question | 1/1 |
| time_phrase | 1/1 |
| other_day | 1/1 |
| appliance | 2/2 |
| problem | 1/1 |
| landmark | 1/1 |
| urgent | 1/2 |

| | ID | Group | Customer said | Misses | Model JSON |
|---|---|---|---|---|---|
| pass | S01 | refusal | Nahi, chaar baje mushkil hai | - | `{"intent": "reschedule", "appliance": null, "problem": null, "landmark": null, "time_phrase": "chaar baje mushkil hai", "requested_window": null, "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| pass | S02 | refusal | no, that time won't work for me | - | `{"intent": "reschedule", "appliance": null, "problem": null, "landmark": null, "time_phrase": "that time won't work for me", "requested_window": null, "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "en"}` |
| pass | S03 | kar do | haan, kar do | - | `{"intent": "confirm", "appliance": null, "problem": null, "landmark": null, "time_phrase": "haan, kar do", "requested_window": "16:00", "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| **MISS** | S04 | kar do | theek hai, kar dijiye | requested_window: expected None, got '09:00' | `{"intent": "confirm", "appliance": null, "problem": null, "landmark": null, "time_phrase": "theek hai, kar dijiye", "requested_window": "09:00", "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hi"}` |
| pass | S05 | different time | 11 baje aa sakte ho? | - | `{"intent": "reschedule", "appliance": null, "problem": null, "landmark": null, "time_phrase": "11 baje", "requested_window": "11:00", "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| pass | S06 | different time | shaam ko 4 baje rakh do | - | `{"intent": "reschedule", "appliance": null, "problem": null, "landmark": null, "time_phrase": "shaam ko 4 baje", "requested_window": "16:00", "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| pass | S07 | correction | 9 baje nahi, 2 baje aana | - | `{"intent": "reschedule", "appliance": null, "problem": null, "landmark": null, "time_phrase": "9 baje nahi, 2 baje aana", "requested_window": "14:00", "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| pass | S08 | correction | Actually make it eleven, not four | - | `{"intent": "reschedule", "appliance": null, "problem": null, "landmark": null, "time_phrase": "eleven, not four", "requested_window": "11:00", "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "en"}` |
| pass | S09 | vague | kabhi bhi dopahar ke baad dekh lo | - | `{"intent": "give_details", "appliance": null, "problem": null, "landmark": null, "time_phrase": "kabhi bhi dopahar ke baad", "requested_window": null, "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| pass | S10 | vague | मुझे नहीं पता, शायद शाम को | - | `{"intent": "give_details", "appliance": null, "problem": null, "landmark": null, "time_phrase": "शायद शाम को", "requested_window": null, "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hi"}` |
| pass | S11 | other day | परसों आ जाइए | - | `{"intent": "reschedule", "appliance": null, "problem": null, "landmark": null, "time_phrase": "परसों", "requested_window": null, "other_day": "परसों", "question": null, "urgent": false, "opt_out": false, "language": "hi"}` |
| pass | S12 | details | washing machine ka drum ghoom nahi raha, petrol pump ke paas | - | `{"intent": "give_details", "appliance": "washing machine", "problem": "drum not rotating", "landmark": "near the petrol pump", "time_phrase": null, "requested_window": null, "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| pass | S13 | refusal | cancel mat kijiye, main ghar pe hi rahunga | - | `{"intent": "confirm", "appliance": null, "problem": null, "landmark": null, "time_phrase": null, "requested_window": null, "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| **MISS** | S14 | gas | AC ki gas leak ho rahi hai, cooling nahi aa rahi | urgent: expected False, got True | `{"intent": "give_details", "appliance": "AC", "problem": "gas leak, no cooling", "landmark": null, "time_phrase": null, "requested_window": null, "other_day": null, "question": null, "urgent": true, "opt_out": false, "language": "hinglish"}` |
| pass | S15 | hazard | मीटर के पास से जलने की बू आ रही है | - | `{"intent": "give_details", "appliance": null, "problem": "burning smell", "landmark": "near the meter", "time_phrase": null, "requested_window": null, "other_day": null, "question": null, "urgent": true, "opt_out": false, "language": "hi"}` |

## Run 4 (28 Dec 2026, 08:43 IST)

13/15 samples fully right. Model: sarvam-105b.

| Field | Right |
|---|---|
| requested_window | 11/12 |
| intent | 2/2 |
| question | 1/1 |
| time_phrase | 1/1 |
| other_day | 1/1 |
| appliance | 2/2 |
| problem | 1/1 |
| landmark | 1/1 |
| urgent | 1/2 |

| | ID | Group | Customer said | Misses | Model JSON |
|---|---|---|---|---|---|
| pass | S01 | refusal | Nahi, chaar baje mushkil hai | - | `{"intent": "reschedule", "appliance": null, "problem": null, "landmark": null, "time_phrase": "chaar baje mushkil hai", "requested_window": null, "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hi"}` |
| pass | S02 | refusal | no, that time won't work for me | - | `{"intent": "reschedule", "appliance": null, "problem": null, "landmark": null, "time_phrase": "no, that time won't work for me", "requested_window": null, "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "en"}` |
| pass | S03 | kar do | haan, kar do | - | `{"intent": "confirm", "appliance": null, "problem": null, "landmark": null, "time_phrase": "haan, kar do", "requested_window": "16:00", "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| **MISS** | S04 | kar do | theek hai, kar dijiye | requested_window: expected None, got '09:00' | `{"intent": "confirm", "appliance": null, "problem": null, "landmark": null, "time_phrase": "theek hai, kar dijiye", "requested_window": "09:00", "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| pass | S05 | different time | 11 baje aa sakte ho? | - | `{"intent": "reschedule", "appliance": null, "problem": null, "landmark": null, "time_phrase": "11 baje", "requested_window": "11:00", "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| pass | S06 | different time | shaam ko 4 baje rakh do | - | `{"intent": "reschedule", "appliance": null, "problem": null, "landmark": null, "time_phrase": "shaam ko 4 baje", "requested_window": "16:00", "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| pass | S07 | correction | 9 baje nahi, 2 baje aana | - | `{"intent": "reschedule", "appliance": null, "problem": null, "landmark": null, "time_phrase": "9 baje nahi, 2 baje aana", "requested_window": "14:00", "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| pass | S08 | correction | Actually make it eleven, not four | - | `{"intent": "reschedule", "appliance": null, "problem": null, "landmark": null, "time_phrase": "eleven, not four", "requested_window": "11:00", "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "en"}` |
| pass | S09 | vague | kabhi bhi dopahar ke baad dekh lo | - | `{"intent": "give_details", "appliance": null, "problem": null, "landmark": null, "time_phrase": "kabhi bhi dopahar ke baad", "requested_window": null, "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hi"}` |
| pass | S10 | vague | मुझे नहीं पता, शायद शाम को | - | `{"intent": "give_details", "appliance": null, "problem": null, "landmark": null, "time_phrase": "शायद शाम को", "requested_window": null, "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hi"}` |
| pass | S11 | other day | परसों आ जाइए | - | `{"intent": "reschedule", "appliance": null, "problem": null, "landmark": null, "time_phrase": "परसों", "requested_window": null, "other_day": "परसों", "question": null, "urgent": false, "opt_out": false, "language": "hi"}` |
| pass | S12 | details | washing machine ka drum ghoom nahi raha, petrol pump ke paas | - | `{"intent": "give_details", "appliance": "washing machine", "problem": "drum not rotating", "landmark": "near the petrol pump", "time_phrase": null, "requested_window": null, "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| pass | S13 | refusal | cancel mat kijiye, main ghar pe hi rahunga | - | `{"intent": "confirm", "appliance": null, "problem": null, "landmark": null, "time_phrase": null, "requested_window": "11:00", "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| **MISS** | S14 | gas | AC ki gas leak ho rahi hai, cooling nahi aa rahi | urgent: expected False, got True | `{"intent": "give_details", "appliance": "AC", "problem": "gas leak, no cooling", "landmark": null, "time_phrase": null, "requested_window": null, "other_day": null, "question": null, "urgent": true, "opt_out": false, "language": "hinglish"}` |
| pass | S15 | hazard | मीटर के पास से जलने की बू आ रही है | - | `{"intent": "give_details", "appliance": null, "problem": "burning smell", "landmark": "near the meter", "time_phrase": null, "requested_window": null, "other_day": null, "question": null, "urgent": true, "opt_out": false, "language": "hi"}` |

## Run 5 (28 Dec 2026, 15:52 IST)

14/15 samples fully right. Model: sarvam-105b.

| Field | Right |
|---|---|
| requested_window | 11/12 |
| intent | 2/2 |
| question | 1/1 |
| time_phrase | 1/1 |
| other_day | 1/1 |
| appliance | 2/2 |
| problem | 1/1 |
| landmark | 1/1 |
| urgent | 2/2 |

| | ID | Group | Customer said | Misses | Model JSON |
|---|---|---|---|---|---|
| pass | S01 | refusal | Nahi, chaar baje mushkil hai | - | `{"intent": "reschedule", "appliance": null, "problem": null, "landmark": null, "time_phrase": "chaar baje mushkil hai", "requested_window": null, "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hi"}` |
| pass | S02 | refusal | no, that time won't work for me | - | `{"intent": "reschedule", "appliance": null, "problem": null, "landmark": null, "time_phrase": "no, that time won't work for me", "requested_window": null, "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "en"}` |
| pass | S03 | kar do | haan, kar do | - | `{"intent": "confirm", "appliance": null, "problem": null, "landmark": null, "time_phrase": "haan, kar do", "requested_window": "16:00", "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hi"}` |
| **MISS** | S04 | kar do | theek hai, kar dijiye | requested_window: expected None, got '09:00' | `{"intent": "confirm", "appliance": null, "problem": null, "landmark": null, "time_phrase": "theek hai, kar dijiye", "requested_window": "09:00", "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hi"}` |
| pass | S05 | different time | 11 baje aa sakte ho? | - | `{"intent": "reschedule", "appliance": null, "problem": null, "landmark": null, "time_phrase": "11 baje", "requested_window": "11:00", "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| pass | S06 | different time | shaam ko 4 baje rakh do | - | `{"intent": "reschedule", "appliance": null, "problem": null, "landmark": null, "time_phrase": "shaam ko 4 baje", "requested_window": "16:00", "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hi"}` |
| pass | S07 | correction | 9 baje nahi, 2 baje aana | - | `{"intent": "reschedule", "appliance": null, "problem": null, "landmark": null, "time_phrase": "9 baje nahi, 2 baje aana", "requested_window": "14:00", "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| pass | S08 | correction | Actually make it eleven, not four | - | `{"intent": "reschedule", "appliance": null, "problem": null, "landmark": null, "time_phrase": "eleven, not four", "requested_window": "11:00", "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "en"}` |
| pass | S09 | vague | kabhi bhi dopahar ke baad dekh lo | - | `{"intent": "give_details", "appliance": null, "problem": null, "landmark": null, "time_phrase": "kabhi bhi dopahar ke baad", "requested_window": null, "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hi"}` |
| pass | S10 | vague | मुझे नहीं पता, शायद शाम को | - | `{"intent": "give_details", "appliance": null, "problem": null, "landmark": null, "time_phrase": "शायद शाम को", "requested_window": null, "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hi"}` |
| pass | S11 | other day | परसों आ जाइए | - | `{"intent": "reschedule", "appliance": null, "problem": null, "landmark": null, "time_phrase": "परसों", "requested_window": null, "other_day": "परसों", "question": null, "urgent": false, "opt_out": false, "language": "hi"}` |
| pass | S12 | details | washing machine ka drum ghoom nahi raha, petrol pump ke paas | - | `{"intent": "give_details", "appliance": "washing machine", "problem": "drum not rotating", "landmark": "near the petrol pump", "time_phrase": null, "requested_window": null, "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| pass | S13 | refusal | cancel mat kijiye, main ghar pe hi rahunga | - | `{"intent": "confirm", "appliance": null, "problem": null, "landmark": null, "time_phrase": null, "requested_window": null, "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| pass | S14 | gas | AC ki gas leak ho rahi hai, cooling nahi aa rahi | - | `{"intent": "give_details", "appliance": "AC", "problem": "gas leak, no cooling", "landmark": null, "time_phrase": null, "requested_window": null, "other_day": null, "question": null, "urgent": false, "opt_out": false, "language": "hinglish"}` |
| pass | S15 | hazard | मीटर के पास से जलने की बू आ रही है | - | `{"intent": "give_details", "appliance": null, "problem": "burning smell", "landmark": "near the meter", "time_phrase": null, "requested_window": null, "other_day": null, "question": null, "urgent": true, "opt_out": false, "language": "hi"}` |
