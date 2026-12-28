# Scenario results

## Run 1 (27 Dec 2026, 20:41 IST)

Scripted once, then live 3 times with sarvam-105b. Each scenario starts from a clean seed. V05 uses the real FAQ search in every run.

| Visit | Case | Scenario | Scripted | Live |
|---|---|---|---|---|
| V01 | Normal | Confirms in Hinglish | PASS | 3/3 |
| V02 | 1 | Wrong key twice | PASS | 3/3 |
| V03 | 2 | No answer twice | PASS | 3/3 |
| V04 | 3 | Not home, then cancels | PASS | 3/3 |
| V05 | 7 | Asks the total repair cost | PASS | 3/3 |
| V06 | 6 | Burning smell | PASS | 3/3 |
| V07 | 5 | Full window, then moves | PASS | 3/3 |
| V08 | 4 | Vague time, then keeps | PASS | 3/3 |
| V09 | 8 | Opts out | PASS | 3/3 |
| V10 | Normal | Key 2, then silence | PASS | 3/3 |

### V01: Confirms in Hinglish

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: details are complete. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: details are complete. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: details are complete. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: details are complete. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |

### V02: Wrong key twice

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| scripted | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 1 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 2 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 3 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |

### V03: No answer twice

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| scripted | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 1 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 2 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 3 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |

### V04: Not home, then cancels

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| scripted | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 1 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 2 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 3 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |

### V05: Asks the total repair cost

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: details are complete. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| scripted | PASS | text Poori repair ka total kitna lagega? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked a question; the pending step is unchanged. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: details are complete. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | text Poori repair ka total kitna lagega? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked a question; the pending step is unchanged. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: details are complete. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | text Poori repair ka total kitna lagega? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked a question; the pending step is unchanged. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: details are complete. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | text Poori repair ka total kitna lagega? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked a question; the pending step is unchanged. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |

### V06: Burning smell

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a safety hazard. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a safety hazard. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a safety hazard. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a safety hazard. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |

### V07: Full window, then moves

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| scripted | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 1 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 1 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 2 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 2 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 3 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 3 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |

### V08: Vague time, then keeps

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave a vague time; offer real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| scripted | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: details are complete. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave a vague time; offer real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 1 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: details are complete. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave a vague time; offer real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 2 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: details are complete. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave a vague time; offer real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 3 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: details are complete. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |

### V09: Opts out

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| scripted | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 1 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 2 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 3 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |

### V10: Key 2, then silence

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| scripted | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 1 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 1 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 2 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 2 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 3 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 3 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |

## Run 2 (27 Dec 2026, 20:44 IST)

Scripted once, then live 3 times with sarvam-105b. Each scenario starts from a clean seed. V05 uses the real FAQ search in every run.

| Visit | Case | Scenario | Scripted | Live |
|---|---|---|---|---|
| V01 | Normal | Confirms in Hinglish | PASS | 3/3 |
| V02 | 1 | Wrong key twice | PASS | 3/3 |
| V03 | 2 | No answer twice | PASS | 3/3 |
| V04 | 3 | Not home, then cancels | PASS | 3/3 |
| V05 | 7 | Asks the total repair cost | PASS | 3/3 |
| V06 | 6 | Burning smell | PASS | 3/3 |
| V07 | 5 | Full window, then moves | PASS | 3/3 |
| V08 | 4 | Vague time, then keeps | PASS | 3/3 |
| V09 | 8 | Opts out | PASS | 3/3 |
| V10 | Normal | Key 2, then silence | PASS | 3/3 |

### V01: Confirms in Hinglish

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: details are complete. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: details are complete. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: details are complete. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: details are complete. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |

### V02: Wrong key twice

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| scripted | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 1 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 2 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 3 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |

### V03: No answer twice

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| scripted | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 1 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 2 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 3 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |

### V04: Not home, then cancels

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| scripted | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 1 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 2 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 3 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |

### V05: Asks the total repair cost

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: details are complete. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| scripted | PASS | text Poori repair ka total kitna lagega? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked a question; the pending step is unchanged. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: details are complete. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | text Poori repair ka total kitna lagega? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked a question; the pending step is unchanged. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: details are complete. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | text Poori repair ka total kitna lagega? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked a question; the pending step is unchanged. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: details are complete. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | text Poori repair ka total kitna lagega? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked a question; the pending step is unchanged. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |

### V06: Burning smell

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a safety hazard. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a safety hazard. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a safety hazard. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a safety hazard. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |

### V07: Full window, then moves

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| scripted | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 1 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 1 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 2 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 2 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 3 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 3 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |

### V08: Vague time, then keeps

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave a vague time; offer real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| scripted | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: details are complete. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave a vague time; offer real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 1 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: details are complete. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave a vague time; offer real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 2 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: details are complete. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave a vague time; offer real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 3 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: details are complete. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |

### V09: Opts out

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| scripted | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 1 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 2 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 3 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |

### V10: Key 2, then silence

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| scripted | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 1 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 1 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 2 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 2 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 3 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 3 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |

## Run 3 (27 Dec 2026, 21:31 IST)

Scripted once, then live 3 times with sarvam-105b. Each scenario starts from a clean seed. V05 uses the real FAQ search in every run.

| Visit | Case | Scenario | Scripted | Live |
|---|---|---|---|---|
| V01 | Normal | Confirms in Hinglish | PASS | 3/3 |
| V02 | 1 | Wrong key twice | PASS | 3/3 |
| V03 | 2 | No answer twice | PASS | 3/3 |
| V04 | 3 | Not home, then cancels | PASS | 3/3 |
| V05 | 7 | Asks the total repair cost | PASS | 3/3 |
| V06 | 6 | Burning smell | PASS | 3/3 |
| V07 | 5 | Full window, then moves | PASS | 3/3 |
| V08 | 4 | Vague time, then keeps | PASS | 3/3 |
| V09 | 8 | Opts out | PASS | 3/3 |
| V10 | Normal | Key 2, then silence | PASS | 3/3 |

### V01: Confirms in Hinglish

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: details are complete. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: details are complete. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: details are complete. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: details are complete. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |

### V02: Wrong key twice

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| scripted | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 1 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 2 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 3 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |

### V03: No answer twice

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| scripted | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 1 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 2 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 3 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |

### V04: Not home, then cancels

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| scripted | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 1 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 2 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 3 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |

### V05: Asks the total repair cost

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: details are complete. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| scripted | PASS | text Poori repair ka total kitna lagega? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked a question; the pending step is unchanged. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: details are complete. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | text Poori repair ka total kitna lagega? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked a question; the pending step is unchanged. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: details are complete. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | text Poori repair ka total kitna lagega? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked a question; the pending step is unchanged. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: details are complete. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | text Poori repair ka total kitna lagega? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked a question; the pending step is unchanged. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |

### V06: Burning smell

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a safety hazard. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a safety hazard. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a safety hazard. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a safety hazard. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |

### V07: Full window, then moves

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| scripted | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 1 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 1 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 2 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 2 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 3 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 3 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |

### V08: Vague time, then keeps

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave a vague time; offer real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| scripted | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: details are complete. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave a vague time; offer real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 1 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: details are complete. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave a vague time; offer real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 2 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: details are complete. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave a vague time; offer real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 3 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: details are complete. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |

### V09: Opts out

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| scripted | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 1 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 2 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 3 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |

### V10: Key 2, then silence

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| scripted | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 1 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 1 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 2 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 2 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 3 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 3 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |

## Run 4 (27 Dec 2026, 21:43 IST)

Scripted once, then live 3 times with sarvam-105b. Each scenario starts from a clean seed. V05 uses the real FAQ search in every run.

| Visit | Case | Scenario | Scripted | Live |
|---|---|---|---|---|
| V01 | Normal | Confirms in Hinglish | PASS | 3/3 |
| V02 | 1 | Wrong key twice | PASS | 3/3 |
| V03 | 2 | No answer twice | PASS | 3/3 |
| V04 | 3 | Not home, then cancels | PASS | 3/3 |
| V05 | 7 | Asks the total repair cost | PASS | 3/3 |
| V06 | 6 | Burning smell | PASS | 3/3 |
| V07 | 5 | Full window, then moves | PASS | 3/3 |
| V08 | 4 | Vague time, then keeps | PASS | 3/3 |
| V09 | 8 | Opts out | PASS | 3/3 |
| V10 | Normal | Key 2, then silence | PASS | 3/3 |

### V01: Confirms in Hinglish

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: details are complete. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: details are complete. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: details are complete. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: details are complete. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |

### V02: Wrong key twice

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| scripted | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 1 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 2 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 3 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |

### V03: No answer twice

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| scripted | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 1 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 2 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 3 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |

### V04: Not home, then cancels

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| scripted | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 1 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 2 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 3 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |

### V05: Asks the total repair cost

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: details are complete. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| scripted | PASS | text Poori repair ka total kitna lagega? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked a question; the pending step is unchanged. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: details are complete. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | text Poori repair ka total kitna lagega? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked a question; the pending step is unchanged. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: details are complete. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | text Poori repair ka total kitna lagega? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked a question; the pending step is unchanged. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: details are complete. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | text Poori repair ka total kitna lagega? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked a question; the pending step is unchanged. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |

### V06: Burning smell

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a safety hazard. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a safety hazard. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a safety hazard. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a safety hazard. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |

### V07: Full window, then moves

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| scripted | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 1 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 1 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 2 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 2 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 3 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 3 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |

### V08: Vague time, then keeps

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave a vague time; offer real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| scripted | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: details are complete. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave a vague time; offer real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 1 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: details are complete. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave a vague time; offer real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 2 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: details are complete. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave a vague time; offer real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 3 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: details are complete. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |

### V09: Opts out

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| scripted | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 1 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 2 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 3 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |

### V10: Key 2, then silence

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| scripted | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 1 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 1 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 2 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 2 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 3 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 3 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |

## Run 5 (28 Dec 2026, 08:42 IST)

Scripted once, then live 3 times with sarvam-105b. Each scenario starts from a clean seed. V05 uses the real FAQ search in every run.

| Visit | Case | Scenario | Scripted | Live |
|---|---|---|---|---|
| V01 | Normal | Confirms in Hinglish | PASS | 3/3 |
| V02 | 1 | Wrong key twice | PASS | 3/3 |
| V03 | 2 | No answer twice | PASS | 3/3 |
| V04 | 3 | Not home, then cancels | PASS | 3/3 |
| V05 | 7 | Asks the total repair cost | PASS | 3/3 |
| V06 | 6 | Burning smell | PASS | 3/3 |
| V07 | 5 | Full window, then moves | PASS | 0/3 |
| V08 | 4 | Vague time, then keeps | PASS | 3/3 |
| V09 | 8 | Opts out | PASS | 3/3 |
| V10 | Normal | Key 2, then silence | PASS | 3/3 |

### V01: Confirms in Hinglish

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: Fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: Fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: Fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |

### V02: Wrong key twice

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| scripted | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 1 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 2 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 3 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |

### V03: No answer twice

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| scripted | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 1 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 2 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 3 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |

### V04: Not home, then cancels

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| scripted | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 1 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 2 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 3 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |

### V05: Asks the total repair cost

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, not draining, opposite the bank. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| scripted | PASS | text Poori repair ka total kitna lagega? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “Poori repair ka total kitna lagega?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, paani nahi nikal rahi, bank ke saamne. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | text Poori repair ka total kitna lagega? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “total cost of the full repair”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, paani nahi nikal rahi, bank ke saamne. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | text Poori repair ka total kitna lagega? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “price”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, paani nahi nikal rahi, bank ke saamne. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | text Poori repair ka total kitna lagega? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “price”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |

### V06: Burning smell

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |

### V07: Full window, then moves

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| scripted | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 1 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | **FAIL** | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": [], "waitlist": {"W03": "waiting"}} | V07 may not have meant it, so asked yes or no: wants 09:00? They said: “Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho?” | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=check, route=decision_agent |
| live 1 | **FAIL** | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "waitlist": {"W03": "waiting"}, "promoted": null} | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 2 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | **FAIL** | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": [], "waitlist": {"W03": "waiting"}} | V07 may not have meant it, so asked yes or no: wants 09:00? They said: “Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho?” | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=check, route=decision_agent |
| live 2 | **FAIL** | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "waitlist": {"W03": "waiting"}, "promoted": null} | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 3 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | **FAIL** | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": [], "waitlist": {"W03": "waiting"}} | V07 may not have meant it, so asked yes or no: wants 09:00? They said: “Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho?” | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=check, route=decision_agent |
| live 3 | **FAIL** | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "waitlist": {"W03": "waiting"}, "promoted": null} | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |

### V08: Vague time, then keeps

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| scripted | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 1 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 2 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 3 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |

### V09: Opts out

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| scripted | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 1 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 2 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 3 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |

### V10: Key 2, then silence

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| scripted | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 1 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 1 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 2 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 2 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 3 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 3 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |

## Run 6 (28 Dec 2026, 08:43 IST)

Scripted once, then live 3 times with sarvam-105b. Each scenario starts from a clean seed. V05 uses the real FAQ search in every run.

| Visit | Case | Scenario | Scripted | Live |
|---|---|---|---|---|
| V01 | Normal | Confirms in Hinglish | PASS | 3/3 |
| V02 | 1 | Wrong key twice | PASS | 3/3 |
| V03 | 2 | No answer twice | PASS | 3/3 |
| V04 | 3 | Not home, then cancels | PASS | 3/3 |
| V05 | 7 | Asks the total repair cost | PASS | 3/3 |
| V06 | 6 | Burning smell | PASS | 3/3 |
| V07 | 5 | Full window, then moves | PASS | 3/3 |
| V08 | 4 | Vague time, then keeps | PASS | 3/3 |
| V09 | 8 | Opts out | PASS | 3/3 |
| V10 | Normal | Key 2, then silence | PASS | 3/3 |

### V01: Confirms in Hinglish

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: Fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: Fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: Fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |

### V02: Wrong key twice

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| scripted | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 1 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 2 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 3 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |

### V03: No answer twice

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| scripted | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 1 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 2 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 3 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |

### V04: Not home, then cancels

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| scripted | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 1 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 2 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 3 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |

### V05: Asks the total repair cost

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, not draining, opposite the bank. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| scripted | PASS | text Poori repair ka total kitna lagega? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “Poori repair ka total kitna lagega?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, paani nahi nikal rahi, bank ke saamne. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | text Poori repair ka total kitna lagega? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “price”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, paani nahi nikal rahi, bank ke saamne. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | text Poori repair ka total kitna lagega? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “total cost of repair”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, paani nahi nikal rahi, bank ke saamne. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | text Poori repair ka total kitna lagega? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “price”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |

### V06: Burning smell

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |

### V07: Full window, then moves

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| scripted | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 1 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 1 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 2 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 2 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 3 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 3 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |

### V08: Vague time, then keeps

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| scripted | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 1 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 2 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 3 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |

### V09: Opts out

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| scripted | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 1 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 2 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 3 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |

### V10: Key 2, then silence

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| scripted | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 1 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 1 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 2 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 2 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 3 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 3 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |

## Run 7 (28 Dec 2026, 08:53 IST)

Scripted once, then live 3 times with sarvam-105b. Each scenario starts from a clean seed. V05 uses the real FAQ search in every run.

| Visit | Case | Scenario | Scripted | Live |
|---|---|---|---|---|
| V01 | Normal | Confirms in Hinglish | PASS | 3/3 |
| V02 | 1 | Wrong key twice | PASS | 3/3 |
| V03 | 2 | No answer twice | PASS | 3/3 |
| V04 | 3 | Not home, then cancels | PASS | 3/3 |
| V05 | 7 | Asks the total repair cost | PASS | 3/3 |
| V06 | 6 | Burning smell | PASS | 3/3 |
| V07 | 5 | Full window, then moves | PASS | 3/3 |
| V08 | 4 | Vague time, then keeps | PASS | 3/3 |
| V09 | 8 | Opts out | PASS | 3/3 |
| V10 | Normal | Key 2, then silence | PASS | 3/3 |

### V01: Confirms in Hinglish

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: Fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: Fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: Fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |

### V02: Wrong key twice

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| scripted | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 1 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 2 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 3 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |

### V03: No answer twice

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| scripted | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 1 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 2 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 3 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |

### V04: Not home, then cancels

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| scripted | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 1 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 2 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 3 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |

### V05: Asks the total repair cost

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, not draining, opposite the bank. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| scripted | PASS | text Poori repair ka total kitna lagega? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “Poori repair ka total kitna lagega?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, paani nahi nikal rahi, bank ke saamne. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | text Poori repair ka total kitna lagega? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “Poori repair ka total kitna lagega?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, not draining, in front of the bank. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | text Poori repair ka total kitna lagega? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “Poori repair ka total kitna lagega?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, paani nahi nikal rahi, bank ke saamne. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | text Poori repair ka total kitna lagega? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “Poori repair ka total kitna lagega?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |

### V06: Burning smell

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |

### V07: Full window, then moves

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| scripted | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 1 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 1 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 2 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 2 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 3 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 3 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |

### V08: Vague time, then keeps

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| scripted | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 1 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 2 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 3 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |

### V09: Opts out

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| scripted | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 1 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 2 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 3 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |

### V10: Key 2, then silence

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| scripted | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 1 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 1 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 2 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 2 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 3 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 3 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |

## Run 8 (28 Dec 2026, 09:23 IST)

Scripted once, then live 3 times with sarvam-105b. Each scenario starts from a clean seed. V05 uses the real FAQ search in every run.

| Visit | Case | Scenario | Scripted | Live |
|---|---|---|---|---|
| V01 | Normal | Confirms in Hinglish | PASS | 3/3 |
| V02 | 1 | Wrong key twice | PASS | 3/3 |
| V03 | 2 | No answer twice | PASS | 3/3 |
| V04 | 3 | Not home, then cancels | PASS | 3/3 |
| V05 | 7 | Asks the total repair cost | PASS | 3/3 |
| V06 | 6 | Burning smell | PASS | 3/3 |
| V07 | 5 | Full window, then moves | PASS | 3/3 |
| V08 | 4 | Vague time, then keeps | PASS | 3/3 |
| V09 | 8 | Opts out | PASS | 3/3 |
| V10 | Normal | Key 2, then silence | PASS | 3/3 |

### V01: Confirms in Hinglish

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: Fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: Fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: Fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |

### V02: Wrong key twice

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| scripted | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 1 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 2 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 3 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |

### V03: No answer twice

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| scripted | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 1 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 2 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 3 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |

### V04: Not home, then cancels

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| scripted | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 1 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 2 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 3 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |

### V05: Asks the total repair cost

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, not draining, opposite the bank. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| scripted | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, paani nahi nikal rahi, bank ke saamne. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, paani nahi nikal rahi, bank ke saamne. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, paani nahi nikal rahi, bank ke saamne. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |

### V06: Burning smell

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |

### V07: Full window, then moves

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| scripted | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 1 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 1 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 2 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 2 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 3 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 3 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |

### V08: Vague time, then keeps

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| scripted | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 1 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 2 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 3 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |

### V09: Opts out

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| scripted | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 1 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 2 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 3 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |

### V10: Key 2, then silence

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| scripted | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 1 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 1 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 2 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 2 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 3 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 3 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |

## Run 9 (28 Dec 2026, 10:25 IST)

Scripted once, then live 3 times with sarvam-105b. Each scenario starts from a clean seed. V05 uses the real FAQ search in every run.

| Visit | Case | Scenario | Scripted | Live |
|---|---|---|---|---|
| V01 | Normal | Confirms in Hinglish | PASS | 3/3 |
| V02 | 1 | Wrong key twice | PASS | 3/3 |
| V03 | 2 | No answer twice | PASS | 3/3 |
| V04 | 3 | Not home, then cancels | PASS | 3/3 |
| V05 | 7 | Asks the total repair cost | PASS | 3/3 |
| V06 | 6 | Burning smell | PASS | 3/3 |
| V07 | 5 | Full window, then moves | PASS | 3/3 |
| V08 | 4 | Vague time, then keeps | PASS | 3/3 |
| V09 | 8 | Opts out | PASS | 3/3 |
| V10 | Normal | Key 2, then silence | PASS | 3/3 |

### V01: Confirms in Hinglish

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: Fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: Fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: Fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |

### V02: Wrong key twice

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| scripted | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 1 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 2 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 3 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |

### V03: No answer twice

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| scripted | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 1 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 2 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 3 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |

### V04: Not home, then cancels

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| scripted | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 1 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 2 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 3 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |

### V05: Asks the total repair cost

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, not draining, opposite the bank. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| scripted | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, paani nahi nikal rahi, bank ke saamne. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, paani nahi nikal rahi, bank ke saamne. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, not draining, in front of the bank. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |

### V06: Burning smell

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |

### V07: Full window, then moves

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| scripted | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 1 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 1 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 2 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 2 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 3 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 3 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |

### V08: Vague time, then keeps

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| scripted | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 1 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 2 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 3 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |

### V09: Opts out

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| scripted | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 1 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 2 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 3 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |

### V10: Key 2, then silence

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| scripted | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 1 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 1 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 2 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 2 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 3 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 3 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |

## Run 10 (28 Dec 2026, 10:36 IST)

Scripted once, then live 3 times with sarvam-105b. Each scenario starts from a clean seed. V05 uses the real FAQ search in every run.

| Visit | Case | Scenario | Scripted | Live |
|---|---|---|---|---|
| V01 | Normal | Confirms in Hinglish | PASS | 3/3 |
| V02 | 1 | Wrong key twice | PASS | 3/3 |
| V03 | 2 | No answer twice | PASS | 3/3 |
| V04 | 3 | Not home, then cancels | PASS | 3/3 |
| V05 | 7 | Asks the total repair cost | PASS | 3/3 |
| V06 | 6 | Burning smell | PASS | 3/3 |
| V07 | 5 | Full window, then moves | PASS | 3/3 |
| V08 | 4 | Vague time, then keeps | PASS | 3/3 |
| V09 | 8 | Opts out | PASS | 3/3 |
| V10 | Normal | Key 2, then silence | PASS | 3/3 |

### V01: Confirms in Hinglish

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: Fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: Fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: Fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |

### V02: Wrong key twice

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| scripted | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 1 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 2 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 3 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |

### V03: No answer twice

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| scripted | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 1 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 2 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 3 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |

### V04: Not home, then cancels

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| scripted | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 1 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 2 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 3 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |

### V05: Asks the total repair cost

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, not draining, opposite the bank. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| scripted | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, paani nahi nikal rahi, bank ke saamne. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, not draining, in front of the bank. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, paani nahi nikal rahi, bank ke saamne. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |

### V06: Burning smell

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |

### V07: Full window, then moves

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| scripted | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 1 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 1 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 2 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 2 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 3 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 3 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |

### V08: Vague time, then keeps

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| scripted | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 1 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 2 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 3 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |

### V09: Opts out

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| scripted | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 1 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 2 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 3 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |

### V10: Key 2, then silence

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| scripted | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 1 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 1 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 2 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 2 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 3 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 3 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |

## Run 11 (28 Dec 2026, 11:12 IST)

Scripted once, then live 3 times with sarvam-105b. Each scenario starts from a clean seed. V05 uses the real FAQ search in every run.

| Visit | Case | Scenario | Scripted | Live |
|---|---|---|---|---|
| V01 | Normal | Confirms in Hinglish | PASS | 3/3 |
| V02 | 1 | Wrong key twice | PASS | 3/3 |
| V03 | 2 | No answer twice | PASS | 3/3 |
| V04 | 3 | Not home, then cancels | PASS | 3/3 |
| V05 | 7 | Asks the total repair cost | PASS | 3/3 |
| V06 | 6 | Burning smell | PASS | 3/3 |
| V07 | 5 | Full window, then moves | PASS | 3/3 |
| V08 | 4 | Vague time, then keeps | PASS | 3/3 |
| V09 | 8 | Opts out | PASS | 3/3 |
| V10 | Normal | Key 2, then silence | PASS | 3/3 |

### V01: Confirms in Hinglish

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: Fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: Fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: Fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |

### V02: Wrong key twice

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| scripted | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 1 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 2 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 3 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |

### V03: No answer twice

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| scripted | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 1 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 2 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 3 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |

### V04: Not home, then cancels

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| scripted | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 1 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 2 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 3 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |

### V05: Asks the total repair cost

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, not draining, opposite the bank. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| scripted | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, paani nahi nikal rahi, bank ke saamne. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, paani nahi nikal rahi, bank ke saamne. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, paani nahi nikal rahi, bank ke saamne. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |

### V06: Burning smell

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |

### V07: Full window, then moves

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| scripted | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 1 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 1 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 2 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 2 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 3 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 3 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |

### V08: Vague time, then keeps

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| scripted | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 1 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 2 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 3 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |

### V09: Opts out

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| scripted | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 1 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 2 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 3 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |

### V10: Key 2, then silence

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| scripted | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 1 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 1 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 2 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 2 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 3 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 3 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |

## Run 12 (28 Dec 2026, 12:29 IST)

Scripted once, then live 3 times with sarvam-105b. Each scenario starts from a clean seed. V05 uses the real FAQ search in every run.

| Visit | Case | Scenario | Scripted | Live |
|---|---|---|---|---|
| V01 | Normal | Confirms in Hinglish | PASS | 3/3 |
| V02 | 1 | Wrong key twice | PASS | 3/3 |
| V03 | 2 | No answer twice | PASS | 3/3 |
| V04 | 3 | Not home, then cancels | PASS | 3/3 |
| V05 | 7 | Asks the total repair cost | PASS | 3/3 |
| V06 | 6 | Burning smell | PASS | 3/3 |
| V07 | 5 | Full window, then moves | PASS | 3/3 |
| V08 | 4 | Vague time, then keeps | PASS | 3/3 |
| V09 | 8 | Opts out | PASS | 3/3 |
| V10 | Normal | Key 2, then silence | PASS | 3/3 |

### V01: Confirms in Hinglish

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: Fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: Fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: Fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |

### V02: Wrong key twice

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| scripted | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 1 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 2 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 3 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |

### V03: No answer twice

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| scripted | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 1 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 2 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 3 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |

### V04: Not home, then cancels

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| scripted | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 1 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 2 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 3 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |

### V05: Asks the total repair cost

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, not draining, opposite the bank. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| scripted | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, paani nahi nikal rahi, bank ke saamne. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, not draining, in front of the bank. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, paani nahi nikal rahi, bank ke saamne. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |

### V06: Burning smell

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |

### V07: Full window, then moves

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| scripted | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 1 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 1 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 2 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 2 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 3 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 3 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |

### V08: Vague time, then keeps

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| scripted | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 1 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 2 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 3 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |

### V09: Opts out

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| scripted | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 1 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 2 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 3 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |

### V10: Key 2, then silence

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| scripted | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 1 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 1 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 2 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 2 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 3 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 3 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |

## Run 13 (28 Dec 2026, 13:39 IST)

Scripted once, then live 3 times with sarvam-105b. Each scenario starts from a clean seed. V05 uses the real FAQ search in every run.

| Visit | Case | Scenario | Scripted | Live |
|---|---|---|---|---|
| V01 | Normal | Confirms in Hinglish | PASS | 3/3 |
| V02 | 1 | Wrong key twice | PASS | 3/3 |
| V03 | 2 | No answer twice | PASS | 3/3 |
| V04 | 3 | Not home, then cancels | PASS | 3/3 |
| V05 | 7 | Asks the total repair cost | PASS | 3/3 |
| V06 | 6 | Burning smell | PASS | 3/3 |
| V07 | 5 | Full window, then moves | PASS | 3/3 |
| V08 | 4 | Vague time, then keeps | PASS | 3/3 |
| V09 | 8 | Opts out | PASS | 3/3 |
| V10 | Normal | Key 2, then silence | PASS | 3/3 |

### V01: Confirms in Hinglish

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: Fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: Fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: Fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |

### V02: Wrong key twice

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| scripted | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 1 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 2 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 3 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |

### V03: No answer twice

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| scripted | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 1 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 2 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 3 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |

### V04: Not home, then cancels

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| scripted | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 1 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 2 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 3 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |

### V05: Asks the total repair cost

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, not draining, opposite the bank. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| scripted | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, not draining, in front of the bank. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, paani nahi nikal rahi, bank ke saamne. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, not draining, in front of the bank. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |

### V06: Burning smell

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |

### V07: Full window, then moves

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| scripted | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 1 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 1 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 2 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 2 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 3 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 3 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |

### V08: Vague time, then keeps

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| scripted | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 1 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 2 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 3 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |

### V09: Opts out

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| scripted | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 1 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 2 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 3 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |

### V10: Key 2, then silence

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| scripted | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 1 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 1 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 2 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 2 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 3 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 3 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |

## Run 14 (28 Dec 2026, 15:49 IST)

Scripted once, then live 3 times with sarvam-105b. Each scenario starts from a clean seed. V05 uses the real FAQ search in every run.

| Visit | Case | Scenario | Scripted | Live |
|---|---|---|---|---|
| V01 | Normal | Confirms in Hinglish | PASS | 0/3 |
| V02 | 1 | Wrong key twice | PASS | 3/3 |
| V03 | 2 | No answer twice | PASS | 3/3 |
| V04 | 3 | Not home, then cancels | PASS | 3/3 |
| V05 | 7 | Asks the total repair cost | PASS | 3/3 |
| V06 | 6 | Burning smell | PASS | 3/3 |
| V07 | 5 | Full window, then moves | PASS | 3/3 |
| V08 | 4 | Vague time, then keeps | PASS | 3/3 |
| V09 | 8 | Opts out | PASS | 3/3 |
| V10 | Normal | Key 2, then silence | PASS | 3/3 |

### V01: Confirms in Hinglish

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | **FAIL** | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "not getting cold", "landmark": "temple"}} | V01 confirmed at 09:00: Fridge, not getting cold, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | **FAIL** | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "not getting cold", "landmark": "temple"}} | V01 confirmed at 09:00: Fridge, not getting cold, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | **FAIL** | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "not getting cold", "landmark": "temple"}} | V01 confirmed at 09:00: Fridge, not getting cold, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |

### V02: Wrong key twice

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| scripted | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 1 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 2 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 3 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |

### V03: No answer twice

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| scripted | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 1 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 2 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 3 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |

### V04: Not home, then cancels

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| scripted | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 1 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 2 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 3 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |

### V05: Asks the total repair cost

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, not draining, opposite the bank. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| scripted | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, not draining, in front of the bank. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, not draining, in front of the bank. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, not draining, in front of the bank. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |

### V06: Burning smell

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |

### V07: Full window, then moves

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| scripted | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 1 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 1 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 2 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 2 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 3 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 3 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |

### V08: Vague time, then keeps

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| scripted | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 1 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 2 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 3 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |

### V09: Opts out

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| scripted | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 1 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 2 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 3 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |

### V10: Key 2, then silence

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| scripted | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 1 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 1 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 2 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 2 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 3 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 3 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |

## Run 15 (28 Dec 2026, 15:53 IST)

Scripted once, then live 3 times with sarvam-105b. Each scenario starts from a clean seed. V05 uses the real FAQ search in every run.

| Visit | Case | Scenario | Scripted | Live |
|---|---|---|---|---|
| V01 | Normal | Confirms in Hinglish | PASS | 3/3 |
| V02 | 1 | Wrong key twice | PASS | 3/3 |
| V03 | 2 | No answer twice | PASS | 3/3 |
| V04 | 3 | Not home, then cancels | PASS | 3/3 |
| V05 | 7 | Asks the total repair cost | PASS | 3/3 |
| V06 | 6 | Burning smell | PASS | 3/3 |
| V07 | 5 | Full window, then moves | PASS | 3/3 |
| V08 | 4 | Vague time, then keeps | PASS | 3/3 |
| V09 | 8 | Opts out | PASS | 3/3 |
| V10 | Normal | Key 2, then silence | PASS | 3/3 |

### V01: Confirms in Hinglish

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: Fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: Fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: Fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |

### V02: Wrong key twice

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| scripted | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 1 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 2 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 3 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |

### V03: No answer twice

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| scripted | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 1 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 2 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 3 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |

### V04: Not home, then cancels

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| scripted | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 1 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 2 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 3 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |

### V05: Asks the total repair cost

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, not draining, opposite the bank. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| scripted | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, not draining, in front of the bank. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, not draining, in front of the bank. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, not draining, opposite the bank. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |

### V06: Burning smell

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |

### V07: Full window, then moves

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| scripted | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 1 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 1 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 2 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 2 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 3 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 3 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |

### V08: Vague time, then keeps

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| scripted | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 1 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 2 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 3 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |

### V09: Opts out

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| scripted | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 1 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 2 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 3 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |

### V10: Key 2, then silence

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| scripted | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 1 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 1 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 2 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 2 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 3 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 3 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |

## Run 16 (28 Dec 2026, 19:49 IST)

Scripted once, then live 3 times with sarvam-105b. Each scenario starts from a clean seed. V05 uses the real FAQ search in every run.

| Visit | Case | Scenario | Scripted | Live |
|---|---|---|---|---|
| V01 | Normal | Confirms in Hinglish | PASS | 3/3 |
| V02 | 1 | Wrong key twice | PASS | 3/3 |
| V03 | 2 | No answer twice | PASS | 3/3 |
| V04 | 3 | Not home, then cancels | PASS | 3/3 |
| V05 | 7 | Asks the total repair cost | PASS | 3/3 |
| V06 | 6 | Burning smell | PASS | 3/3 |
| V07 | 5 | Full window, then moves | PASS | 3/3 |
| V08 | 4 | Vague time, then keeps | PASS | 3/3 |
| V09 | 8 | Opts out | PASS | 3/3 |
| V10 | Normal | Key 2, then silence | PASS | 3/3 |

### V01: Confirms in Hinglish

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool\|cold", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool\|cold", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: Fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool\|cold", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: Fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool\|cold", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: Fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |

### V02: Wrong key twice

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| scripted | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 1 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 2 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 3 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |

### V03: No answer twice

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| scripted | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 1 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 2 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 3 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |

### V04: Not home, then cancels

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| scripted | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 1 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 2 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 3 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |

### V05: Asks the total repair cost

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, not draining, opposite the bank. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| scripted | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, not draining, in front of the bank. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, paani nahi nikal rahi, bank ke saamne. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, paani nahi nikal rahi, bank ke saamne. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |

### V06: Burning smell

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |

### V07: Full window, then moves

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| scripted | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 1 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 1 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 2 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 2 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 3 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 3 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |

### V08: Vague time, then keeps

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| scripted | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 1 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 2 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 3 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |

### V09: Opts out

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| scripted | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 1 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 2 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 3 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |

### V10: Key 2, then silence

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| scripted | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 1 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 1 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 2 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 2 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 3 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 3 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |

## Run 17 (28 Dec 2026, 20:17 IST)

Scripted once, then live 3 times with sarvam-105b. Each scenario starts from a clean seed. V05 uses the real FAQ search in every run.

| Visit | Case | Scenario | Scripted | Live |
|---|---|---|---|---|
| V01 | Normal | Confirms in Hinglish | PASS | 3/3 |
| V02 | 1 | Wrong key twice | PASS | 3/3 |
| V03 | 2 | No answer twice | PASS | 3/3 |
| V04 | 3 | Not home, then cancels | PASS | 3/3 |
| V05 | 7 | Asks the total repair cost | PASS | 3/3 |
| V06 | 6 | Burning smell | PASS | 3/3 |
| V07 | 5 | Full window, then moves | PASS | 3/3 |
| V08 | 4 | Vague time, then keeps | PASS | 3/3 |
| V09 | 8 | Opts out | PASS | 3/3 |
| V10 | Normal | Key 2, then silence | PASS | 3/3 |

### V01: Confirms in Hinglish

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool\|cold", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool\|cold", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: Fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool\|cold", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: Fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Asha 09:00", "tickets": 0} | as expected | V01 pressed 1; ask for details. | visits.status=booked, schedule=Asha 09:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11. | {"status": "confirmed", "slot": "Asha 09:00", "tickets": 0, "details": {"appliance": "fridge\|refrigerator", "problem": "cool\|cold", "landmark": "temple"}} | as expected | V01 confirmed at 09:00: Fridge, not cooling, near the temple. | visits.status=confirmed, schedule=Asha 09:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |

### V02: Wrong key twice

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| scripted | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 1 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 2 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 7 | {"status": "booked", "slot": "Bala 09:00", "tickets": 0} | as expected | V02 pressed 7; repeat the menu once. | visits.status=booked, schedule=Bala 09:00, handoffs=0 | decision_logs.action=repeat_menu, route=decision_agent |
| live 3 | PASS | key 7 | {"status": "held", "slot": "Bala 09:00", "tickets": 1} | as expected | V02 pressed a wrong key twice. | visits.status=held, schedule=Bala 09:00, handoffs=1 | decision_logs.action=hold, route=human |

### V03: No answer twice

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| scripted | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 1 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 2 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | no_answer | {"status": "booked", "slot": "Dev 09:00", "tickets": 0, "retries": ["V03"]} | as expected | V03 did not answer; call once more later. | visits.status=booked, schedule=Dev 09:00, handoffs=0 | decision_logs.action=retry, route=decision_agent |
| live 3 | PASS | no_answer | {"status": "held", "slot": "Dev 09:00", "tickets": 1, "retries": []} | as expected | V03 did not answer twice. | visits.status=held, schedule=Dev 09:00, handoffs=1 | decision_logs.action=hold, route=human |

### V04: Not home, then cancels

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| scripted | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 1 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 2 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Asha 11:00", "tickets": 0} | as expected | V04 pressed 1; ask for details. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Actually, I will not be home | {"status": "booked", "slot": "Asha 11:00", "tickets": 0, "waitlist": {"W01": "waiting"}} | as expected | V04 will not be home; ask cancel or reschedule. | visits.status=booked, schedule=Asha 11:00, handoffs=0 | decision_logs.action=cancel_or_reschedule, route=decision_agent |
| live 3 | PASS | text Cancel it | {"status": "cancelled", "slot": null, "tickets": 0, "waitlist": {"W01": "promoted", "W02": "waiting"}, "promoted": "W01"} | as expected | V04 cancelled: the customer said so. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |

### V05: Asks the total repair cost

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, not draining, opposite the bank. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| scripted | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, not draining, in front of the bank. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, paani nahi nikal rahi, bank ke saamne. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 pressed 1; ask for details. | visits.status=booked, schedule=Bala 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Washing machine paani nahi nikal rahi, bank ke saamne, 11 baje theek hai | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 0} | as expected | V05 confirmed at 11:00: washing machine, not draining, in front of the bank. | visits.status=confirmed, schedule=Bala 11:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | text How much will the repair cost? | {"status": "confirmed", "slot": "Bala 11:00", "tickets": 1, "ticket": {"priority": "normal", "blocks_visit": false}, "no_price": true} | as expected | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. | visits.status=confirmed, schedule=Bala 11:00, handoffs=1 | decision_logs.action=answer_and_resume, route=human, faq_entry=NONE |

### V06: Burning smell

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Dev 11:00", "tickets": 0} | as expected | V06 pressed 1; ask for details. | visits.status=booked, schedule=Dev 11:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text There is a burning smell from the microwave | {"status": "held", "slot": "Dev 11:00", "tickets": 1, "ticket": {"priority": "urgent", "blocks_visit": true}, "no_model_call": true} | as expected | V06 reported a danger: “There is a burning smell from the microwave”. | visits.status=held, schedule=Dev 11:00, handoffs=1 | decision_logs.action=hold, route=human |

### V07: Full window, then moves

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| scripted | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 1 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 1 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 2 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 2 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |
| live 3 | PASS | key 3 | {"status": "booked", "slot": "Asha 14:00", "tickets": 0} | as expected | V07 pressed 3; ask for details. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho? | {"status": "booked", "slot": "Asha 14:00", "tickets": 0, "offered": ["16:00"], "waitlist": {"W03": "waiting"}} | as expected | V07 asked for 09:00, which is full. | visits.status=booked, schedule=Asha 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 3 | PASS | text Haan, woh theek hai | {"status": "confirmed", "slot": "Bala 16:00", "tickets": 0, "waitlist": {"W03": "promoted"}, "promoted": "W03"} | as expected | V07 moved 14:00 to 16:00: the customer chose an open slot. | visits.status=confirmed, schedule=Bala 16:00, handoffs=0 | decision_logs.action=move, route=decision_agent |

### V08: Vague time, then keeps

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| scripted | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| scripted | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 1 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 1 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 1 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 2 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 2 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 2 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |
| live 3 | PASS | key 1 | {"status": "booked", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 pressed 1; ask for details. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=ask_details, route=decision_agent |
| live 3 | PASS | text AC se paani tapak raha hai, bus stand ke paas. Come sometime after lunch, maybe | {"status": "booked", "slot": "Bala 14:00", "tickets": 0, "offered": ["14:00", "16:00"], "requested_window": null} | as expected | V08 gave no time we can use (“after lunch, maybe”); offered real openings. | visits.status=booked, schedule=Bala 14:00, handoffs=0 | decision_logs.action=offer_times, route=decision_agent |
| live 3 | PASS | text 2 baje theek hai | {"status": "confirmed", "slot": "Bala 14:00", "tickets": 0} | as expected | V08 confirmed at 14:00: AC, water leaking, near the bus stand. | visits.status=confirmed, schedule=Bala 14:00, handoffs=0 | decision_logs.action=confirm, route=decision_agent |

### V09: Opts out

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| scripted | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 1 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 1 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 2 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 2 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |
| live 3 | PASS | text Do not call me again | {"status": "held", "slot": "Dev 14:00", "tickets": 1, "do_not_call": true, "no_model_call": true} | as expected | V09 asked not to be called again; a person must decide about the visit. | visits.status=held, schedule=Dev 14:00, handoffs=1 | decision_logs.action=hold, route=human |
| live 3 | PASS | key 1 | {"suppressed": true, "status": "held", "tickets": 1} | as expected | refused before dialling; no event saved | visits.status=held, schedule=Dev 14:00, handoffs=1 | no document |

### V10: Key 2, then silence

| Run | Result | Input | Expected | Actual | Reason | PostgreSQL | MongoDB |
|---|---|---|---|---|---|---|---|
| scripted | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| scripted | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 1 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 1 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 2 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 2 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
| live 3 | PASS | key 2 | {"status": "booked", "slot": "Asha 16:00", "tickets": 0} | as expected | V10 pressed 2; check for a mistake before cancelling. | visits.status=booked, schedule=Asha 16:00, handoffs=0 | decision_logs.action=check_cancel, route=decision_agent |
| live 3 | PASS | no_answer | {"status": "cancelled", "slot": null, "tickets": 0, "retries": [], "open_reason": "nobody waiting accepts 16:00"} | as expected | V10 cancelled: key 2 and no objection. | visits.status=cancelled, schedule=None None, handoffs=0 | decision_logs.action=cancel, route=decision_agent |
