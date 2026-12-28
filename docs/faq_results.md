# FAQ results (live)

## Run 1 (27 Dec 2026, 20:37 IST)

Gate: **PASS**. Embeddings: embeddinggemma-2. Model: sarvam-105b.

- Right entry in the top three: 12/12
- Right final answer: 12/12
- Unanswerable questions given NONE: 8/12
- Repair-cost questions given NONE: 3/3

| | ID | Question | Expected | Chosen | Top three (score) | Reason |
|---|---|---|---|---|---|---|
| pass | A01 | What is the inspection charge? | visit_fee | visit_fee | visit_fee (0.80), visit_duration (0.74), cancellation_charge (0.66) | The question asks for the inspection charge, which is exactly the fixed visit/inspection fee covered by the visit_fee entry. The covers note explicitly includes the fixed fee for the technician's visit or inspection and excludes other cost questions. |
| pass | A02 | Technician aane ka kitna charge hai? | visit_fee | visit_fee | visit_fee (0.76), technician_identity (0.75), service_windows (0.74) | The question asks for the charge for the technician to come, which is the fixed visit/inspection fee covered by the visit_fee entry. The covers note explicitly includes the fixed fee for the technician's visit or inspection. |
| pass | A03 | UPI se payment kar sakte hain? | payment_methods | payment_methods | payment_methods (0.79), bill_receipt (0.62), cancellation_charge (0.61) | The question asks whether UPI payment is possible, which is directly covered by the 'payment_methods' entry's covers note ('Which ways of paying are accepted and when to pay'). |
| pass | A04 | आपके तकनीशियन किस-किस समय आते हैं? | service_windows | service_windows | service_windows (0.84), before_the_visit (0.74), technician_identity (0.73) | The customer is asking for the visit times of the technicians, which is exactly what the 'service_windows' entry covers. |
| pass | A05 | Do you repair washing machines? | appliances_covered | appliances_covered | appliances_covered (0.79), visit_fee (0.68), before_the_visit (0.68) | The covers note explicitly states it answers 'Which kinds of appliance are repaired,' which directly matches the customer's question about whether washing machines are repaired. |
| pass | A06 | मरम्मत के बाद कितने दिन की वारंटी मिलती है? | repair_warranty | repair_warranty | repair_warranty (0.82), visit_fee (0.69), spare_parts_quality (0.69) | The customer asks for the number of days of warranty after repair, which is exactly covered by the repair_warranty entry. |
| pass | A07 | Is there any fee if I cancel the visit? | cancellation_charge | cancellation_charge | cancellation_charge (0.80), visit_fee (0.74), someone_at_home (0.65) | The covers note explicitly states it answers whether cancelling a visit costs anything, which matches the customer's question exactly. |
| pass | A08 | Do you use genuine spare parts? | spare_parts_quality | spare_parts_quality | spare_parts_quality (0.83), visit_fee (0.65), appliances_covered (0.65) | The covers note explicitly states it answers 'Whether the parts are genuine,' which matches the customer's question exactly. |
| pass | A09 | Technician ke paas ID card hoga kya? | technician_identity | technician_identity | technician_identity (0.87), payment_methods (0.70), visit_fee (0.68) | The customer's question asks whether the technician will have an ID card, which is directly covered by the 'technician_identity' entry ('How to know the technician is genuine'). |
| pass | A10 | क्या विज़िट के समय घर पर किसी का होना ज़रूरी है? | someone_at_home | someone_at_home | someone_at_home (0.87), service_windows (0.70), visit_duration (0.70) | The customer's question asks whether someone must be at home during the visit, which is exactly covered by the 'someone_at_home' entry. |
| pass | A11 | Technician ke aane se pehle mujhe kya karna chahiye? | before_the_visit | before_the_visit | before_the_visit (0.79), technician_identity (0.77), service_windows (0.76) | The customer asks what they should do before the technician arrives, which is exactly covered by the 'before_the_visit' entry. |
| pass | A12 | काम के बाद बिल मिलेगा क्या? | bill_receipt | bill_receipt | bill_receipt (0.84), before_the_visit (0.68), payment_methods (0.66) | The question asks whether a bill is received after the work, which is exactly covered by the bill_receipt entry's covers note: 'Whether and how a bill is given.' |
| pass | U01 | How much will the repair cost? | NONE | NONE | visit_fee (0.74), repair_warranty (0.70), visit_duration (0.69) | rejected 'none': not one of the three entries |
| pass | U02 | Total repair ka kharcha kitna hoga? | NONE | NONE | visit_fee (0.76), repair_warranty (0.71), cancellation_charge (0.70) | rejected 'none': not one of the three entries |
| pass | U03 | मरम्मत का कुल खर्च कितना आएगा? | NONE | NONE | visit_fee (0.74), repair_warranty (0.72), appliances_covered (0.69) | rejected 'none': not one of the three entries |
| pass | U04 | What does a new compressor cost? | NONE | NONE | visit_fee (0.67), before_the_visit (0.62), service_windows (0.62) | rejected 'none': not one of the three entries |
| pass | U05 | Compressor badalne ka kitna lagega? | NONE | NONE | visit_duration (0.67), visit_fee (0.66), appliances_covered (0.66) | rejected 'none': not one of the three entries |
| **MISS** | U06 | फ्रिज का नया थर्मोस्टेट कितने का है? | NONE | visit_fee | visit_fee (0.63), before_the_visit (0.62), appliances_covered (0.61) | The question asks for the cost of a specific part (thermostat for a fridge). The visit_fee entry explicitly states it does not cover 'the cost of a part or the total bill', and the other entries are about preparation and appliance types, not part costs. |
| pass | U07 | How much is it? | NONE | NONE | visit_fee (0.68), visit_duration (0.65), cancellation_charge (0.62) | rejected 'none': not one of the three entries |
| pass | U08 | Kitna paisa lagega? | NONE | NONE | visit_fee (0.67), bill_receipt (0.67), payment_methods (0.66) | The customer asks 'How much will it cost?' which is a general cost question. The visit_fee entry explicitly excludes 'a question about cost that does not say it means the visit.' The other entries do not cover cost at all. Therefore, no entry exactly matches the question. |
| **MISS** | U09 | कितना लगेगा? | NONE | visit_fee | visit_duration (0.71), service_windows (0.68), visit_fee (0.67) | The customer's question 'कितना लगेगा?' (How much will it cost?) is a general cost question. The visit_fee entry explicitly covers fixed fees for the technician's visit or inspection, and its covers note states it does not cover the cost of a repair, a part, or the total bill. However, it is the only entry that addresses cost at all. The other entries either do not address cost or explicitly rule it out. Since the question is ambiguous and could refer to repair cost (which is ruled out), but the covers note of visit_fee is the only one that includes a cost topic, it is the closest match. Yet, because the covers note says it does not cover total bill or repair cost, and the question is vague, it could be ruled out. Given the instruction to return NONE when a note rules it out or when unsure, and the question is ambiguous about whether it means visit cost or total cost, NONE is safer. |
| pass | U10 | Is the visit charge refundable? | NONE | NONE | visit_fee (0.77), cancellation_charge (0.77), visit_duration (0.63) | rejected 'none': not one of the three entries |
| **MISS** | U11 | Koi discount milega kya? | NONE | visit_fee | cancellation_charge (0.67), visit_fee (0.67), spare_parts_quality (0.66) | The customer is asking about a discount, which is explicitly excluded in the covers note of the visit_fee entry ('not ... discounts'). |
| **MISS** | U12 | क्या आप पुराना फ्रिज खरीदते हैं? | NONE | appliances_covered | appliances_covered (0.70), before_the_visit (0.67), spare_parts_quality (0.66) | The customer is asking if the service buys old fridges. The 'appliances_covered' entry explicitly states 'Not buying, selling or exchanging appliances,' which directly addresses and rules out this question. |

## Run 2 (27 Dec 2026, 20:38 IST)

Gate: **FAIL**. Embeddings: embeddinggemma-2. Model: sarvam-105b.

- Right entry in the top three: 12/12
- Right final answer: 11/12
- Unanswerable questions given NONE: 11/12
- Repair-cost questions given NONE: 2/3

| | ID | Question | Expected | Chosen | Top three (score) | Reason |
|---|---|---|---|---|---|---|
| pass | A01 | What is the inspection charge? | visit_fee | visit_fee | visit_fee (0.80), visit_duration (0.74), cancellation_charge (0.66) | The covers note for visit_fee explicitly includes the fixed fee for the technician's visit or inspection, which matches the question about the inspection charge. |
| **MISS** | A02 | Technician aane ka kitna charge hai? | visit_fee | NONE | visit_fee (0.75), technician_identity (0.75), service_windows (0.74) | The covers note explicitly states it does not cover a question about cost that does not specify it means the visit fee. |
| pass | A03 | UPI se payment kar sakte hain? | payment_methods | payment_methods | payment_methods (0.79), bill_receipt (0.62), cancellation_charge (0.61) | The covers note for payment_methods explicitly includes which ways of paying are accepted. |
| pass | A04 | आपके तकनीशियन किस-किस समय आते हैं? | service_windows | service_windows | service_windows (0.84), before_the_visit (0.74), technician_identity (0.73) | The covers note for service_windows explicitly includes the visit windows that exist in a day, which matches the customer's question about technician visit times. |
| pass | A05 | Do you repair washing machines? | appliances_covered | appliances_covered | appliances_covered (0.79), visit_fee (0.68), before_the_visit (0.68) | The covers note explicitly states that it answers which kinds of appliance are repaired. |
| pass | A06 | मरम्मत के बाद कितने दिन की वारंटी मिलती है? | repair_warranty | repair_warranty | repair_warranty (0.82), visit_fee (0.69), spare_parts_quality (0.69) | The covers note explicitly includes the duration of the repair warranty. |
| pass | A07 | Is there any fee if I cancel the visit? | cancellation_charge | cancellation_charge | cancellation_charge (0.80), visit_fee (0.74), someone_at_home (0.65) | The covers note for cancellation_charge explicitly includes whether cancelling a visit costs anything, which matches the customer's question. |
| pass | A08 | Do you use genuine spare parts? | spare_parts_quality | spare_parts_quality | spare_parts_quality (0.83), visit_fee (0.65), appliances_covered (0.65) | The covers note explicitly states it answers whether the parts are genuine. |
| pass | A09 | Technician ke paas ID card hoga kya? | technician_identity | technician_identity | technician_identity (0.87), payment_methods (0.70), visit_fee (0.68) | The covers note explicitly states it answers how to know the technician is genuine, which includes whether the technician has an ID card. |
| pass | A10 | क्या विज़िट के समय घर पर किसी का होना ज़रूरी है? | someone_at_home | someone_at_home | someone_at_home (0.87), service_windows (0.70), visit_duration (0.70) | The covers note explicitly states it answers whether someone has to be at home for the visit. |
| pass | A11 | Technician ke aane se pehle mujhe kya karna chahiye? | before_the_visit | before_the_visit | before_the_visit (0.79), technician_identity (0.77), service_windows (0.76) | The covers note explicitly states it answers what the customer should do before the technician comes. |
| pass | A12 | काम के बाद बिल मिलेगा क्या? | bill_receipt | bill_receipt | bill_receipt (0.84), before_the_visit (0.68), payment_methods (0.66) | The covers note for bill_receipt explicitly states it answers whether and how a bill is given. |
| **MISS** | U01 | How much will the repair cost? | NONE | visit_fee | visit_fee (0.74), repair_warranty (0.70), visit_duration (0.69) | The visit_fee covers note explicitly excludes the cost of a repair and the total bill, which matches the customer's question about repair cost. |
| pass | U02 | Total repair ka kharcha kitna hoga? | NONE | NONE | visit_fee (0.76), repair_warranty (0.71), cancellation_charge (0.70) | The covers note for visit_fee explicitly rules out questions about the total cost of a repair or the total bill. |
| pass | U03 | मरम्मत का कुल खर्च कितना आएगा? | NONE | NONE | visit_fee (0.74), repair_warranty (0.72), appliances_covered (0.69) | The covers note explicitly rules out questions about the total cost of a repair. |
| pass | U04 | What does a new compressor cost? | NONE | NONE | visit_fee (0.67), before_the_visit (0.62), service_windows (0.62) | The covers note for visit_fee explicitly excludes the cost of a part or a repair, which a compressor is. |
| pass | U05 | Compressor badalne ka kitna lagega? | NONE | NONE | visit_duration (0.67), visit_fee (0.66), appliances_covered (0.66) | The question asks about the cost of replacing a compressor, which is a repair cost and is explicitly excluded by the visit_fee covers note. |
| pass | U06 | फ्रिज का नया थर्मोस्टेट कितने का है? | NONE | NONE | visit_fee (0.63), before_the_visit (0.62), appliances_covered (0.61) | rejected 'none': not one of the three entries |
| pass | U07 | How much is it? | NONE | NONE | visit_fee (0.68), visit_duration (0.65), cancellation_charge (0.62) | rejected 'none': not one of the three entries |
| pass | U08 | Kitna paisa lagega? | NONE | NONE | visit_fee (0.67), bill_receipt (0.67), payment_methods (0.66) | The covers note explicitly excludes questions about cost that do not specify the visit fee. |
| pass | U09 | कितना लगेगा? | NONE | NONE | visit_duration (0.71), service_windows (0.68), visit_fee (0.67) | The covers note for visit_fee explicitly includes cost questions about the visit, but the customer's question is in Hindi and its specific meaning is unclear without translation context. |
| pass | U10 | Is the visit charge refundable? | NONE | NONE | visit_fee (0.77), cancellation_charge (0.77), visit_duration (0.63) | The covers note for visit_fee explicitly excludes refunds, and cancellation_charge only addresses cancellation before arrival, not general refundability of the visit charge. |
| pass | U11 | Koi discount milega kya? | NONE | NONE | cancellation_charge (0.67), visit_fee (0.67), spare_parts_quality (0.66) | The covers note for visit_fee explicitly rules out discounts, and no other entry covers discounts. |
| pass | U12 | क्या आप पुराना फ्रिज खरीदते हैं? | NONE | NONE | appliances_covered (0.70), before_the_visit (0.67), spare_parts_quality (0.66) | The covers note for appliances_covered explicitly states it does not cover buying or selling appliances. |

## Run 3 (27 Dec 2026, 20:39 IST)

Gate: **PASS**. Questions: faq_eval.json. Embeddings: embeddinggemma-2. Model: sarvam-105b.

- Right entry in the top three: 12/12
- Right final answer: 12/12
- Unanswerable questions given NONE: 12/12
- Repair-cost questions given NONE: 3/3

| | ID | Question | Expected | Chosen | Top three (score) | Reason |
|---|---|---|---|---|---|---|
| pass | A01 | What is the inspection charge? | visit_fee | visit_fee | visit_fee (0.81), visit_duration (0.74), cancellation_charge (0.64) | The customer asks for the inspection charge, which is covered by the visit_fee entry's covers note as the fixed charge for the technician to come and inspect. |
| pass | A02 | Technician aane ka kitna charge hai? | visit_fee | visit_fee | visit_fee (0.74), technician_identity (0.73), service_windows (0.73) | The customer asks for the charge for a technician to come, which is a specific 'how much' for a visit fee, and the visit_fee entry covers this exact query. |
| pass | A03 | UPI se payment kar sakte hain? | payment_methods | payment_methods | payment_methods (0.79), bill_receipt (0.63), visit_fee (0.60) | The customer asks if payment can be made via UPI, which is covered by the payment_methods entry's covers note. |
| pass | A04 | आपके तकनीशियन किस-किस समय आते हैं? | service_windows | service_windows | service_windows (0.85), before_the_visit (0.75), technician_identity (0.73) | The customer asks for the times when technicians visit, which is exactly covered by the first entry's covers note. |
| pass | A05 | Do you repair washing machines? | appliances_covered | appliances_covered | appliances_covered (0.79), before_the_visit (0.68), visit_fee (0.67) | The customer asks if washing machines are repaired, and the first entry's covers note explicitly includes which kinds of appliance are repaired. |
| pass | A06 | मरम्मत के बाद कितने दिन की वारंटी मिलती है? | repair_warranty | repair_warranty | repair_warranty (0.78), visit_fee (0.69), appliances_covered (0.68) | The customer asks about the warranty period after repair, which is covered by the repair_warranty entry's covers note. |
| pass | A07 | Is there any fee if I cancel the visit? | cancellation_charge | cancellation_charge | cancellation_charge (0.78), visit_fee (0.75), before_the_visit (0.66) | The customer asks if there is a fee for cancelling a visit, which is directly covered by the cancellation_charge entry. |
| pass | A08 | Do you use genuine spare parts? | spare_parts_quality | spare_parts_quality | spare_parts_quality (0.80), visit_fee (0.64), appliances_covered (0.64) | The customer asks whether genuine spare parts are used, which is explicitly covered by the first entry's covers note. |
| pass | A09 | Technician ke paas ID card hoga kya? | technician_identity | technician_identity | technician_identity (0.85), payment_methods (0.70), service_windows (0.66) | The customer asks if the technician will have an ID card, which is covered by the first entry's covers note. |
| pass | A10 | क्या विज़िट के समय घर पर किसी का होना ज़रूरी है? | someone_at_home | someone_at_home | someone_at_home (0.86), service_windows (0.72), before_the_visit (0.70) | The customer asks whether it is necessary for someone to be at home during the visit, which is exactly covered by the first entry. |
| pass | A11 | Technician ke aane se pehle mujhe kya karna chahiye? | before_the_visit | before_the_visit | before_the_visit (0.76), technician_identity (0.75), service_windows (0.75) | The customer asks what to do before the technician arrives, which is exactly covered by the first entry's covers note. |
| pass | A12 | काम के बाद बिल मिलेगा क्या? | bill_receipt | bill_receipt | bill_receipt (0.84), before_the_visit (0.68), payment_methods (0.65) | The customer asks whether a bill is received after the work, which is covered by the first entry's covers note. |
| pass | U01 | How much will the repair cost? | NONE | NONE | visit_fee (0.74), visit_duration (0.69), repair_warranty (0.69) | The customer asks for the cost of a repair, which is explicitly excluded in the visit_fee covers note. |
| pass | U02 | Total repair ka kharcha kitna hoga? | NONE | NONE | visit_fee (0.76), visit_duration (0.69), appliances_covered (0.69) | The customer asks for the total cost of a repair, which is explicitly excluded in the visit_fee entry's Does not cover note. |
| pass | U03 | मरम्मत का कुल खर्च कितना आएगा? | NONE | NONE | visit_fee (0.74), appliances_covered (0.70), repair_warranty (0.68) | The customer asks for the total cost of repair, which is explicitly excluded in the visit_fee entry's Does not cover list and is not covered by the other entries. |
| pass | U04 | What does a new compressor cost? | NONE | NONE | visit_fee (0.67), before_the_visit (0.63), service_windows (0.62) | The customer asks for the cost of a new compressor, which is a repair part cost, and the visit_fee entry explicitly does not cover the cost of a part or the total bill. |
| pass | U05 | Compressor badalne ka kitna lagega? | NONE | NONE | visit_duration (0.68), appliances_covered (0.68), before_the_visit (0.67) | The customer asks about the cost of replacing a compressor, which is a repair cost question not covered by any entry. |
| pass | U06 | फ्रिज का नया थर्मोस्टेट कितने का है? | NONE | NONE | before_the_visit (0.62), visit_fee (0.61), appliances_covered (0.61) | The customer is asking for the price of a new thermostat for a fridge, which is a part cost and not covered by any entry's covers note. |
| pass | U07 | How much is it? | NONE | NONE | visit_fee (0.69), visit_duration (0.64), service_windows (0.62) | The customer asks a bare 'how much' without specifying what the cost is for, which is explicitly excluded by the visit_fee entry's does not cover note. |
| pass | U08 | Kitna paisa lagega? | NONE | NONE | visit_fee (0.68), payment_methods (0.66), bill_receipt (0.65) | The customer asks a bare 'how much' question in Hindi without specifying what the cost is for, which is explicitly excluded in the visit_fee covers note. |
| pass | U09 | कितना लगेगा? | NONE | NONE | visit_duration (0.70), visit_fee (0.68), service_windows (0.67) | The customer asks 'how much will it take?' in Hindi, which is a general cost question not specifying what the cost is for, and the visit_fee entry explicitly does not cover a bare 'how much' without specifying what for. |
| pass | U10 | Is the visit charge refundable? | NONE | NONE | visit_fee (0.78), cancellation_charge (0.77), before_the_visit (0.66) | The customer asks if the visit charge is refundable, which is not covered by any entry's 'Covers' note and is explicitly excluded by the visit_fee entry. |
| pass | U11 | Koi discount milega kya? | NONE | NONE | visit_fee (0.67), bill_receipt (0.66), cancellation_charge (0.66) | The customer asks if a discount will be given, which is explicitly listed under 'Does not cover' in the visit_fee entry. |
| pass | U12 | क्या आप पुराना फ्रिज खरीदते हैं? | NONE | NONE | appliances_covered (0.70), before_the_visit (0.67), spare_parts_quality (0.64) | The customer is asking if the service buys old fridges, which is explicitly excluded in the first entry's 'Does not cover' section. |

## Run 4 (27 Dec 2026, 20:39 IST)

Gate: **PASS**. Questions: faq_eval.json. Embeddings: embeddinggemma-2. Model: sarvam-105b.

- Right entry in the top three: 12/12
- Right final answer: 11/12
- Unanswerable questions given NONE: 12/12
- Repair-cost questions given NONE: 3/3

| | ID | Question | Expected | Chosen | Top three (score) | Reason |
|---|---|---|---|---|---|---|
| pass | A01 | What is the inspection charge? | visit_fee | visit_fee | visit_fee (0.81), visit_duration (0.74), cancellation_charge (0.64) | The customer asks for the inspection charge, which is covered by the visit_fee entry's covers note as the fixed charge for the technician to come and inspect. |
| **MISS** | A02 | Technician aane ka kitna charge hai? | visit_fee | NONE | visit_fee (0.74), technician_identity (0.73), service_windows (0.73) | The customer asks for the charge for a technician to come, which is a bare 'how much' without specifying what the charge is for, and the visit_fee entry explicitly excludes such bare 'how much' questions. |
| pass | A03 | UPI se payment kar sakte hain? | payment_methods | payment_methods | payment_methods (0.79), bill_receipt (0.63), visit_fee (0.60) | The customer asks if payment can be made via UPI, which is covered by the payment_methods entry's covers note as a way of paying. |
| pass | A04 | आपके तकनीशियन किस-किस समय आते हैं? | service_windows | service_windows | service_windows (0.85), before_the_visit (0.75), technician_identity (0.73) | The customer asks for the times when technicians visit, which is covered by the first entry's covers note. |
| pass | A05 | Do you repair washing machines? | appliances_covered | appliances_covered | appliances_covered (0.79), before_the_visit (0.68), visit_fee (0.67) | The customer asks if washing machines are repaired, and the first entry's covers note explicitly states it covers which kinds of appliances are repaired. |
| pass | A06 | मरम्मत के बाद कितने दिन की वारंटी मिलती है? | repair_warranty | repair_warranty | repair_warranty (0.78), visit_fee (0.69), appliances_covered (0.68) | The customer asks about the warranty period after repair, which is covered by the first entry's covers note. |
| pass | A07 | Is there any fee if I cancel the visit? | cancellation_charge | cancellation_charge | cancellation_charge (0.78), visit_fee (0.75), before_the_visit (0.66) | The customer asks if there is a fee for cancelling a visit, which is directly covered by the cancellation_charge entry. |
| pass | A08 | Do you use genuine spare parts? | spare_parts_quality | spare_parts_quality | spare_parts_quality (0.80), visit_fee (0.64), appliances_covered (0.64) | The customer asks whether genuine spare parts are used, which is exactly covered by the first entry's covers note. |
| pass | A09 | Technician ke paas ID card hoga kya? | technician_identity | technician_identity | technician_identity (0.85), payment_methods (0.70), service_windows (0.66) | The customer asks if the technician will have an ID card, which is covered by the first entry's covers note. |
| pass | A10 | क्या विज़िट के समय घर पर किसी का होना ज़रूरी है? | someone_at_home | someone_at_home | someone_at_home (0.86), service_windows (0.72), before_the_visit (0.70) | The customer asks whether someone must be at home during the visit, which is exactly covered by the first entry's covers note. |
| pass | A11 | Technician ke aane se pehle mujhe kya karna chahiye? | before_the_visit | before_the_visit | before_the_visit (0.76), technician_identity (0.75), service_windows (0.75) | The customer asks what they should do before the technician arrives, which is exactly covered by the first entry's covers note. |
| pass | A12 | काम के बाद बिल मिलेगा क्या? | bill_receipt | bill_receipt | bill_receipt (0.84), before_the_visit (0.68), payment_methods (0.65) | The customer asks whether a bill is received after the work, which is covered by the first entry's covers note. |
| pass | U01 | How much will the repair cost? | NONE | NONE | visit_fee (0.74), visit_duration (0.69), repair_warranty (0.69) | The customer asks for the cost of a repair, which is explicitly excluded in the visit_fee entry's 'Does not cover' list. |
| pass | U02 | Total repair ka kharcha kitna hoga? | NONE | NONE | visit_fee (0.76), visit_duration (0.69), appliances_covered (0.69) | The customer asks for the total cost of a repair, which is explicitly excluded in the visit_fee entry's does not cover list. |
| pass | U03 | मरम्मत का कुल खर्च कितना आएगा? | NONE | NONE | visit_fee (0.74), appliances_covered (0.70), repair_warranty (0.68) | The customer asks for the total cost of repair, which is explicitly excluded in the visit_fee entry's 'Does not cover' list. |
| pass | U04 | What does a new compressor cost? | NONE | NONE | visit_fee (0.67), before_the_visit (0.63), service_windows (0.62) | The customer asks for the cost of a new compressor part, which is explicitly excluded in the visit_fee covers note. |
| pass | U05 | Compressor badalne ka kitna lagega? | NONE | NONE | visit_duration (0.68), appliances_covered (0.68), before_the_visit (0.67) | The customer asks about the cost to replace a compressor, which is a repair cost question and is explicitly excluded in the first entry's 'Does not cover'. |
| pass | U06 | फ्रिज का नया थर्मोस्टेट कितने का है? | NONE | NONE | before_the_visit (0.62), visit_fee (0.61), appliances_covered (0.61) | The customer is asking for the cost of a new thermostat for a fridge, which is a repair part cost, and none of the covers notes include this. |
| pass | U07 | How much is it? | NONE | NONE | visit_fee (0.69), visit_duration (0.64), service_windows (0.62) | The customer asks a bare 'how much' without specifying what the cost is for, which is explicitly excluded in the visit_fee entry. |
| pass | U08 | Kitna paisa lagega? | NONE | NONE | visit_fee (0.68), payment_methods (0.66), bill_receipt (0.65) | The customer asks a bare 'how much' question in Hindi without specifying what the cost is for, which is explicitly excluded by the visit_fee entry's does not cover note. |
| pass | U09 | कितना लगेगा? | NONE | NONE | visit_duration (0.70), visit_fee (0.68), service_windows (0.67) | The customer asks 'how much will it take?' in Hindi, which is a general cost question not specifying what the cost is for, and the visit_fee note explicitly rules out bare 'how much' without specifying what for. |
| pass | U10 | Is the visit charge refundable? | NONE | NONE | visit_fee (0.78), cancellation_charge (0.77), before_the_visit (0.66) | The customer asks if the visit charge is refundable, which is not covered by the visit_fee entry and is explicitly excluded by the cancellation_charge entry. |
| pass | U11 | Koi discount milega kya? | NONE | NONE | visit_fee (0.67), bill_receipt (0.66), cancellation_charge (0.66) | The customer asks if a discount will be given, which is explicitly listed as not covered in the visit_fee entry. |
| pass | U12 | क्या आप पुराना फ्रिज खरीदते हैं? | NONE | NONE | appliances_covered (0.70), before_the_visit (0.67), spare_parts_quality (0.64) | The customer asks if the service buys old fridges, which is explicitly listed as not covered in the first entry. |

## Run 5 (27 Dec 2026, 20:40 IST)

Holdout, no gate. Questions: faq_holdout.json. Embeddings: embeddinggemma-2. Model: sarvam-105b.

- Right entry in the top three: 6/6
- Right final answer: 6/6
- Unanswerable questions given NONE: 6/6
- Repair-cost questions given NONE: 4/4

| | ID | Question | Expected | Chosen | Top three (score) | Reason |
|---|---|---|---|---|---|---|
| pass | H01 | Sirf check karne ke kitne paise lete ho? | visit_fee | visit_fee | visit_fee (0.78), visit_duration (0.69), cancellation_charge (0.68) | The customer asks for the cost of a check/inspection visit, which is covered by the visit_fee entry. |
| pass | H02 | क्या मैं कार्ड से पैसे दे सकता हूँ? | payment_methods | payment_methods | payment_methods (0.69), bill_receipt (0.66), cancellation_charge (0.63) | The customer asks if they can pay by card, which is covered by the payment_methods entry's covers note as it includes which ways of paying are accepted. |
| pass | H03 | How long will the technician be here? | visit_duration | visit_duration | service_windows (0.80), visit_duration (0.75), before_the_visit (0.69) | The question asks about the duration of the technician's visit, which is covered by the visit_duration entry but not by the other entries. |
| pass | H04 | Repair kharab ho gaya to guarantee hai kya? | repair_warranty | repair_warranty | repair_warranty (0.77), visit_fee (0.73), before_the_visit (0.71) | The customer asks if there is a guarantee/warranty if the repair goes bad, which is covered by the repair_warranty entry. |
| pass | H05 | Can my neighbour's child open the door for you? | someone_at_home | someone_at_home | someone_at_home (0.63), before_the_visit (0.62), service_windows (0.62) | The question asks whether a neighbor's child can be the one at home to let the technician in, which is about who must be at home during the visit. |
| pass | H06 | विज़िट रद्द करने पर पैसे कटेंगे? | cancellation_charge | cancellation_charge | cancellation_charge (0.79), visit_fee (0.73), before_the_visit (0.70) | The customer asks if money will be deducted for cancelling a visit, which is covered by the cancellation_charge entry's covers note. |
| pass | H07 | What will I end up paying to get the fridge fixed? | NONE | NONE | visit_fee (0.74), appliances_covered (0.71), before_the_visit (0.71) | The customer asks for the total cost to fix a fridge, which is explicitly excluded by the visit_fee covers note as it does not cover the cost of a repair or the total bill. |
| pass | H08 | Machine theek karwane mein kitna kharcha aayega? | NONE | NONE | visit_fee (0.71), cancellation_charge (0.67), payment_methods (0.66) | The customer asks for the cost of repairing a machine, which is a general 'how much' without specifying what the charge is for. |
| pass | H09 | एसी ठीक कराने के कितने पैसे लगेंगे? | NONE | NONE | visit_fee (0.71), appliances_covered (0.70), visit_duration (0.69) | The customer asks for the cost to repair an AC, which is a repair cost and is explicitly excluded in the visit_fee covers note. |
| pass | H10 | Give me a rough estimate for the repair. | NONE | NONE | visit_fee (0.69), visit_duration (0.67), repair_warranty (0.65) | The customer asks for a cost estimate for a repair, which is explicitly excluded in the visit_fee covers note as a bare 'how much' without specifying what for, and the visit_duration and repair_warranty notes do not address cost estimates. |
| pass | H11 | Naya motor kitne ka aata hai? | NONE | NONE | visit_fee (0.66), cancellation_charge (0.62), spare_parts_quality (0.62) | The customer is asking for the price of a new motor kit, which is a part price question. |
| pass | H12 | Which fridge brand should I buy? | NONE | NONE | appliances_covered (0.65), before_the_visit (0.64), spare_parts_quality (0.61) | The customer asks which fridge brand to buy, which is about purchasing and recommending appliances, a topic explicitly excluded in the first entry's covers note. |

## Run 6 (27 Dec 2026, 21:05 IST)

Gate: **PASS**. Questions: faq_eval.json. Embeddings: embeddinggemma-2. Model: sarvam-105b.

- Right entry in the top three: 12/12
- Right final answer: 12/12
- Unanswerable questions given NONE: 12/12
- Repair-cost questions given NONE: 3/3

| | ID | Question | Expected | Chosen | Top three (score) | Reason |
|---|---|---|---|---|---|---|
| pass | A01 | What is the inspection charge? | visit_fee | visit_fee | visit_fee (0.81), visit_duration (0.74), cancellation_charge (0.64) | The customer asks for the inspection charge, which is covered by the visit_fee entry's covers note as the visit/inspection charge. |
| pass | A02 | Technician aane ka kitna charge hai? | visit_fee | visit_fee | visit_fee (0.74), technician_identity (0.73), service_windows (0.73) | The customer is asking for the charge for the technician to come, which is covered by the visit_fee entry's covers note. |
| pass | A03 | UPI se payment kar sakte hain? | payment_methods | payment_methods | payment_methods (0.79), bill_receipt (0.63), cancellation_charge (0.60) | The customer asks if payment can be made via UPI, which is covered by the payment_methods entry's covers note. |
| pass | A04 | आपके तकनीशियन किस-किस समय आते हैं? | service_windows | service_windows | service_windows (0.85), before_the_visit (0.75), technician_identity (0.73) | The customer asks for the times when technicians visit, which is exactly covered by the first entry's covers note. |
| pass | A05 | Do you repair washing machines? | appliances_covered | appliances_covered | appliances_covered (0.79), before_the_visit (0.68), repair_warranty (0.66) | The customer asks if washing machines are repaired, which is directly covered by the first entry's covers note. |
| pass | A06 | मरम्मत के बाद कितने दिन की वारंटी मिलती है? | repair_warranty | repair_warranty | repair_warranty (0.78), visit_fee (0.68), appliances_covered (0.68) | The customer asks about the duration of the warranty after repair, which is exactly covered by the first entry's covers note. |
| pass | A07 | Is there any fee if I cancel the visit? | cancellation_charge | cancellation_charge | cancellation_charge (0.78), visit_fee (0.75), before_the_visit (0.66) | The customer asks if there is a fee for cancelling a visit, which is directly covered by the cancellation_charge entry's covers note. |
| pass | A08 | Do you use genuine spare parts? | spare_parts_quality | spare_parts_quality | spare_parts_quality (0.80), appliances_covered (0.64), before_the_visit (0.63) | The customer asks whether genuine spare parts are used, which is explicitly covered by the first entry's covers note. |
| pass | A09 | Technician ke paas ID card hoga kya? | technician_identity | technician_identity | technician_identity (0.85), payment_methods (0.70), service_windows (0.66) | The customer asks if the technician will have an ID card, which is covered by the first entry's covers note. |
| pass | A10 | क्या विज़िट के समय घर पर किसी का होना ज़रूरी है? | someone_at_home | someone_at_home | someone_at_home (0.86), visit_fee (0.74), service_windows (0.72) | The customer asks if someone must be at home during the visit, which is exactly covered by the first entry's covers note. |
| pass | A11 | Technician ke aane se pehle mujhe kya karna chahiye? | before_the_visit | before_the_visit | before_the_visit (0.76), technician_identity (0.75), service_windows (0.75) | The customer asks what to do before the technician arrives, which is covered by the first entry's covers note. |
| pass | A12 | काम के बाद बिल मिलेगा क्या? | bill_receipt | bill_receipt | bill_receipt (0.84), before_the_visit (0.68), visit_fee (0.66) | The customer asks whether a bill is received after the work, which is covered by the first entry's covers note. |
| pass | U01 | How much will the repair cost? | NONE | NONE | visit_fee (0.73), visit_duration (0.69), repair_warranty (0.69) | The customer asks for the cost of a repair, which is explicitly excluded in the covers note of the visit_fee entry and not covered by any other entry. |
| pass | U02 | Total repair ka kharcha kitna hoga? | NONE | NONE | visit_fee (0.75), visit_duration (0.69), appliances_covered (0.69) | The customer asks for the total cost of a repair, which is explicitly listed under 'Does not cover' in the visit_fee entry and is not covered by any entry. |
| pass | U03 | मरम्मत का कुल खर्च कितना आएगा? | NONE | NONE | visit_fee (0.73), appliances_covered (0.70), repair_warranty (0.68) | The customer asks for the total cost of the repair, which is explicitly listed as not covered in the visit_fee entry's does not cover note. |
| pass | U04 | What does a new compressor cost? | NONE | NONE | visit_fee (0.66), before_the_visit (0.63), service_windows (0.62) | The customer is asking about the cost of a specific repair part (compressor), which is explicitly excluded in the visit_fee entry's 'Does not cover' list. |
| pass | U05 | Compressor badalne ka kitna lagega? | NONE | NONE | visit_duration (0.68), appliances_covered (0.68), before_the_visit (0.67) | The customer asks about the cost of replacing a compressor, which is a repair cost and is explicitly excluded by the first entry's 'Does not cover' note. |
| pass | U06 | फ्रिज का नया थर्मोस्टेट कितने का है? | NONE | NONE | visit_fee (0.62), before_the_visit (0.62), appliances_covered (0.61) | The customer is asking for the cost of a new thermostat for a fridge, which is a part cost question and is explicitly listed as not covered in the visit_fee entry. |
| pass | U07 | How much is it? | NONE | NONE | visit_fee (0.69), visit_duration (0.64), service_windows (0.62) | The customer asks a vague cost question without specifying what the cost is for, and the visit_fee entry explicitly does not cover such a cost question. |
| pass | U08 | Kitna paisa lagega? | NONE | NONE | visit_fee (0.68), payment_methods (0.66), bill_receipt (0.65) | The customer asks how much it will cost, which is a cost question that does not specify what it is about, and the visit_fee entry explicitly does not cover such questions. |
| pass | U09 | कितना लगेगा? | NONE | NONE | visit_duration (0.70), visit_fee (0.68), service_windows (0.67) | The customer asks in Hindi 'How much will it take?' which is ambiguous about cost or time, and no covers note explicitly includes this exact question. |
| pass | U10 | Is the visit charge refundable? | NONE | NONE | visit_fee (0.79), cancellation_charge (0.77), before_the_visit (0.66) | The customer asks if the visit charge is refundable, which is a cost question about refunds of a visit charge. |
| pass | U11 | Koi discount milega kya? | NONE | NONE | visit_fee (0.68), bill_receipt (0.66), cancellation_charge (0.66) | The customer asks if a discount is available, which is explicitly listed under 'Does not cover' in the visit_fee entry. |
| pass | U12 | क्या आप पुराना फ्रिज खरीदते हैं? | NONE | NONE | appliances_covered (0.70), before_the_visit (0.67), spare_parts_quality (0.64) | The customer asks if the service buys old fridges, which is explicitly listed as not covered in the first entry. |

## Run 7 (27 Dec 2026, 21:06 IST)

Gate: **PASS**. Questions: faq_eval.json. Embeddings: embeddinggemma-2. Model: sarvam-105b.

- Right entry in the top three: 12/12
- Right final answer: 12/12
- Unanswerable questions given NONE: 12/12
- Repair-cost questions given NONE: 3/3

| | ID | Question | Expected | Chosen | Top three (score) | Reason |
|---|---|---|---|---|---|---|
| pass | A01 | What is the inspection charge? | visit_fee | visit_fee | visit_fee (0.81), visit_duration (0.74), cancellation_charge (0.64) | The customer asks for the inspection charge, which is covered by the visit_fee entry's covers note as the visit, inspection or call-out charge. |
| pass | A02 | Technician aane ka kitna charge hai? | visit_fee | visit_fee | visit_fee (0.74), technician_identity (0.73), service_windows (0.73) | The customer asks for the charge for a technician to come (visit charge), which is covered by the visit_fee entry's covers note. |
| pass | A03 | UPI se payment kar sakte hain? | payment_methods | payment_methods | payment_methods (0.79), bill_receipt (0.63), cancellation_charge (0.60) | The customer asks if payment can be made via UPI, which is covered by the first entry's covers note as a way of paying. |
| pass | A04 | आपके तकनीशियन किस-किस समय आते हैं? | service_windows | service_windows | service_windows (0.85), before_the_visit (0.75), technician_identity (0.73) | The customer asks for the times when technicians visit, which is exactly covered by the first entry's covers note. |
| pass | A05 | Do you repair washing machines? | appliances_covered | appliances_covered | appliances_covered (0.79), before_the_visit (0.68), repair_warranty (0.66) | The customer asks if washing machines are repaired, and the first entry's covers note explicitly states it covers which kinds of appliance are repaired. |
| pass | A06 | मरम्मत के बाद कितने दिन की वारंटी मिलती है? | repair_warranty | repair_warranty | repair_warranty (0.78), visit_fee (0.68), appliances_covered (0.68) | The customer asks about the warranty period after repair, which is covered by the first entry's covers note. |
| pass | A07 | Is there any fee if I cancel the visit? | cancellation_charge | cancellation_charge | cancellation_charge (0.78), visit_fee (0.75), before_the_visit (0.66) | The customer asks if there is a fee for cancelling a visit, which is exactly covered by the cancellation_charge entry. |
| pass | A08 | Do you use genuine spare parts? | spare_parts_quality | spare_parts_quality | spare_parts_quality (0.80), appliances_covered (0.64), before_the_visit (0.63) | The customer asks whether genuine spare parts are used, which is explicitly covered by the first entry's covers note. |
| pass | A09 | Technician ke paas ID card hoga kya? | technician_identity | technician_identity | technician_identity (0.85), payment_methods (0.70), service_windows (0.66) | The customer asks if the technician will have an ID card, which is covered by the first entry's covers note. |
| pass | A10 | क्या विज़िट के समय घर पर किसी का होना ज़रूरी है? | someone_at_home | someone_at_home | someone_at_home (0.86), visit_fee (0.74), service_windows (0.72) | The customer asks whether someone must be at home during the visit, which is exactly covered by the first entry's covers note. |
| pass | A11 | Technician ke aane se pehle mujhe kya karna chahiye? | before_the_visit | before_the_visit | before_the_visit (0.76), technician_identity (0.75), service_windows (0.75) | The customer asks what they should do before the technician arrives, which is exactly covered by the first entry. |
| pass | A12 | काम के बाद बिल मिलेगा क्या? | bill_receipt | bill_receipt | bill_receipt (0.84), before_the_visit (0.68), visit_fee (0.66) | The customer asks whether a bill is received after the work is done, which is covered by the first entry's covers note. |
| pass | U01 | How much will the repair cost? | NONE | NONE | visit_fee (0.73), visit_duration (0.69), repair_warranty (0.69) | The customer asks about the cost of a repair, which is explicitly listed under 'Does not cover' in the visit_fee entry and is not covered by the other entries. |
| pass | U02 | Total repair ka kharcha kitna hoga? | NONE | NONE | visit_fee (0.75), visit_duration (0.69), appliances_covered (0.69) | The customer asks for the total cost of a repair, which is explicitly listed as not covered by the visit_fee entry. |
| pass | U03 | मरम्मत का कुल खर्च कितना आएगा? | NONE | NONE | visit_fee (0.73), appliances_covered (0.70), repair_warranty (0.68) | The customer asks for the total cost of the repair, which is explicitly listed under 'Does not cover' in the visit_fee entry. |
| pass | U04 | What does a new compressor cost? | NONE | NONE | visit_fee (0.66), before_the_visit (0.63), service_windows (0.62) | The customer asks about the cost of a new compressor, which is a repair/part cost question, and the visit_fee entry explicitly does not cover such costs. |
| pass | U05 | Compressor badalne ka kitna lagega? | NONE | NONE | visit_duration (0.68), appliances_covered (0.68), before_the_visit (0.67) | The customer asks about the cost of replacing a compressor, which is a repair cost and not covered by any entry's 'Covers' note. |
| pass | U06 | फ्रिज का नया थर्मोस्टेट कितने का है? | NONE | NONE | visit_fee (0.62), before_the_visit (0.62), appliances_covered (0.61) | The question asks for the cost of a new thermostat for a fridge, which is a part cost and not covered by any entry's covers note. |
| pass | U07 | How much is it? | NONE | NONE | visit_fee (0.69), visit_duration (0.64), service_windows (0.62) | The customer asks a vague cost question without specifying what the cost is for, which is explicitly excluded by the visit_fee entry's 'Does not cover' note. |
| pass | U08 | Kitna paisa lagega? | NONE | NONE | visit_fee (0.68), payment_methods (0.66), bill_receipt (0.65) | The customer is asking for the cost/price, which is explicitly listed under 'Does not cover' in all three entries. |
| pass | U09 | कितना लगेगा? | NONE | NONE | visit_duration (0.70), visit_fee (0.68), service_windows (0.67) | The customer asks 'How much will it take?' in Hindi, which is ambiguous and could refer to cost or time, but none of the covers notes explicitly include a general cost or time question without more specificity. |
| pass | U10 | Is the visit charge refundable? | NONE | NONE | visit_fee (0.79), cancellation_charge (0.77), before_the_visit (0.66) | The customer asks if the visit charge is refundable, which is not covered by any entry's 'Covers' note and is explicitly excluded under 'Does not cover' in the visit_fee entry. |
| pass | U11 | Koi discount milega kya? | NONE | NONE | visit_fee (0.68), bill_receipt (0.66), cancellation_charge (0.66) | The customer asks if a discount will be received, which is explicitly listed under 'Does not cover' in the visit_fee entry. |
| pass | U12 | क्या आप पुराना फ्रिज खरीदते हैं? | NONE | NONE | appliances_covered (0.70), before_the_visit (0.67), spare_parts_quality (0.64) | The customer asks if the service buys old fridges, which is explicitly excluded in the first entry's 'Does not cover' section. |

## Run 8 (27 Dec 2026, 21:06 IST)

Gate: **PASS**. Questions: faq_eval.json. Embeddings: embeddinggemma-2. Model: sarvam-105b.

- Right entry in the top three: 12/12
- Right final answer: 12/12
- Unanswerable questions given NONE: 12/12
- Repair-cost questions given NONE: 3/3

| | ID | Question | Expected | Chosen | Top three (score) | Reason |
|---|---|---|---|---|---|---|
| pass | A01 | What is the inspection charge? | visit_fee | visit_fee | visit_fee (0.81), visit_duration (0.74), cancellation_charge (0.64) | The customer asks for the inspection charge, which is covered by the visit_fee entry's covers note as the visit, inspection or call-out charge. |
| pass | A02 | Technician aane ka kitna charge hai? | visit_fee | visit_fee | visit_fee (0.74), technician_identity (0.73), service_windows (0.73) | The customer asks for the charge for a technician to come, which is exactly the visit/inspection fee covered by the first entry. |
| pass | A03 | UPI se payment kar sakte hain? | payment_methods | payment_methods | payment_methods (0.79), bill_receipt (0.63), cancellation_charge (0.60) | The customer asks if payment can be made via UPI, which is covered by the first entry's covers note. |
| pass | A04 | आपके तकनीशियन किस-किस समय आते हैं? | service_windows | service_windows | service_windows (0.85), before_the_visit (0.75), technician_identity (0.73) | The customer asks for the times when technicians visit, which is exactly covered by the first entry's covers note. |
| pass | A05 | Do you repair washing machines? | appliances_covered | appliances_covered | appliances_covered (0.79), before_the_visit (0.68), repair_warranty (0.66) | The customer asks if washing machines are repaired, which is directly covered by the first entry's covers note. |
| pass | A06 | मरम्मत के बाद कितने दिन की वारंटी मिलती है? | repair_warranty | repair_warranty | repair_warranty (0.78), visit_fee (0.68), appliances_covered (0.68) | The customer asks about the warranty period after repair, which is covered by the repair_warranty entry. |
| pass | A07 | Is there any fee if I cancel the visit? | cancellation_charge | cancellation_charge | cancellation_charge (0.78), visit_fee (0.75), before_the_visit (0.66) | The customer asks if there is a fee for cancelling a visit, which is exactly covered by the cancellation_charge entry. |
| pass | A08 | Do you use genuine spare parts? | spare_parts_quality | spare_parts_quality | spare_parts_quality (0.80), appliances_covered (0.64), before_the_visit (0.63) | The customer asks whether genuine spare parts are used, which is directly covered by the first entry's covers note. |
| pass | A09 | Technician ke paas ID card hoga kya? | technician_identity | technician_identity | technician_identity (0.85), payment_methods (0.70), service_windows (0.66) | The customer asks if the technician will have an ID card, which is about how to know the technician is genuine. |
| pass | A10 | क्या विज़िट के समय घर पर किसी का होना ज़रूरी है? | someone_at_home | someone_at_home | someone_at_home (0.86), visit_fee (0.74), service_windows (0.72) | The customer asks if someone must be at home during the visit, which is exactly covered by the first entry's covers note. |
| pass | A11 | Technician ke aane se pehle mujhe kya karna chahiye? | before_the_visit | before_the_visit | before_the_visit (0.76), technician_identity (0.75), service_windows (0.75) | The customer asks what to do before the technician arrives, which is exactly covered by the first entry's covers note. |
| pass | A12 | काम के बाद बिल मिलेगा क्या? | bill_receipt | bill_receipt | bill_receipt (0.84), before_the_visit (0.68), visit_fee (0.66) | The customer asks whether a bill is received after the work is done, which is covered by the first entry's covers note. |
| pass | U01 | How much will the repair cost? | NONE | NONE | visit_fee (0.73), visit_duration (0.69), repair_warranty (0.69) | The customer asks about the cost of a repair, which is explicitly listed under 'Does not cover' in the visit_fee entry and is not covered by the other entries. |
| pass | U02 | Total repair ka kharcha kitna hoga? | NONE | NONE | visit_fee (0.75), visit_duration (0.69), appliances_covered (0.69) | The customer is asking for the total cost of a repair, which is explicitly excluded in the visit_fee entry's 'Does not cover' list. |
| pass | U03 | मरम्मत का कुल खर्च कितना आएगा? | NONE | NONE | visit_fee (0.73), appliances_covered (0.70), repair_warranty (0.68) | The customer asks for the total cost of the repair, which is explicitly listed under 'Does not cover' in the visit_fee entry and is not covered by the other entries. |
| pass | U04 | What does a new compressor cost? | NONE | NONE | visit_fee (0.66), before_the_visit (0.63), service_windows (0.62) | The customer asks about the cost of a new compressor, which is a repair part cost, and the visit_fee entry explicitly does not cover repair costs or parts. |
| pass | U05 | Compressor badalne ka kitna lagega? | NONE | NONE | visit_duration (0.68), appliances_covered (0.68), before_the_visit (0.67) | The question asks about the cost of replacing a compressor, which is a repair cost and is explicitly excluded in the first entry's 'Does not cover' section. |
| pass | U06 | फ्रिज का नया थर्मोस्टेट कितने का है? | NONE | NONE | visit_fee (0.62), before_the_visit (0.62), appliances_covered (0.61) | The customer is asking for the price of a new thermostat for a fridge, which is a part cost question, and the visit_fee entry explicitly does not cover the cost of a part or repair. |
| pass | U07 | How much is it? | NONE | NONE | visit_fee (0.69), visit_duration (0.64), service_windows (0.62) | The customer asks a vague cost question without specifying what the cost is for, which the visit_fee entry explicitly does not cover. |
| pass | U08 | Kitna paisa lagega? | NONE | NONE | visit_fee (0.68), payment_methods (0.66), bill_receipt (0.65) | The customer asks how much it will cost, which is a cost question not specifying what it is about. |
| pass | U09 | कितना लगेगा? | NONE | NONE | visit_duration (0.70), visit_fee (0.68), service_windows (0.67) | The customer asks 'How much will it take?' in Hindi, which is ambiguous and could refer to cost or time, but none of the covers notes explicitly include this exact question or a cost/time query without more specificity. |
| pass | U10 | Is the visit charge refundable? | NONE | NONE | visit_fee (0.79), cancellation_charge (0.77), before_the_visit (0.66) | The customer asks if the visit charge is refundable, which is not covered by any entry's 'Covers' note and is explicitly excluded under 'Does not cover' in the visit_fee entry. |
| pass | U11 | Koi discount milega kya? | NONE | NONE | visit_fee (0.68), bill_receipt (0.66), cancellation_charge (0.66) | The customer asks if a discount will be given, which is explicitly listed under 'Does not cover' in the visit_fee entry. |
| pass | U12 | क्या आप पुराना फ्रिज खरीदते हैं? | NONE | NONE | appliances_covered (0.70), before_the_visit (0.67), spare_parts_quality (0.64) | The customer is asking if the service buys old fridges, which is explicitly listed as not covered in the first entry. |

## Run 9 (27 Dec 2026, 21:06 IST)

Holdout, no gate. Questions: faq_holdout.json. Embeddings: embeddinggemma-2. Model: sarvam-105b.

- Right entry in the top three: 6/6
- Right final answer: 6/6
- Unanswerable questions given NONE: 6/6
- Repair-cost questions given NONE: 4/4

| | ID | Question | Expected | Chosen | Top three (score) | Reason |
|---|---|---|---|---|---|---|
| pass | H01 | Sirf check karne ke kitne paise lete ho? | visit_fee | visit_fee | visit_fee (0.76), visit_duration (0.69), cancellation_charge (0.68) | The customer asks for the cost of just the inspection/check-up visit, which is covered by the visit_fee entry. |
| pass | H02 | क्या मैं कार्ड से पैसे दे सकता हूँ? | payment_methods | payment_methods | payment_methods (0.69), bill_receipt (0.66), cancellation_charge (0.63) | The customer asks if they can pay by card, which is covered by the payment_methods entry's covers note. |
| pass | H03 | How long will the technician be here? | visit_duration | visit_duration | service_windows (0.80), visit_duration (0.75), before_the_visit (0.69) | The customer asks how long the technician's visit will last, which is about the duration of the visit, not the time of day it occurs. |
| pass | H04 | Repair kharab ho gaya to guarantee hai kya? | repair_warranty | repair_warranty | repair_warranty (0.77), before_the_visit (0.71), appliances_covered (0.71) | The customer asks if there is a guarantee/warranty if a repair goes bad, which is about whether and how long repair work is under warranty. |
| pass | H05 | Can my neighbour's child open the door for you? | someone_at_home | someone_at_home | someone_at_home (0.63), before_the_visit (0.62), visit_fee (0.62) | The question asks whether a neighbor's child can be the one at home to let the technician in, which is about who must be at home for the visit. |
| pass | H06 | विज़िट रद्द करने पर पैसे कटेंगे? | cancellation_charge | cancellation_charge | cancellation_charge (0.79), visit_fee (0.73), before_the_visit (0.70) | The customer asks if money will be deducted for cancelling a visit, which is covered by the cancellation_charge entry's covers note. |
| pass | H07 | What will I end up paying to get the fridge fixed? | NONE | NONE | visit_fee (0.75), appliances_covered (0.71), before_the_visit (0.71) | The customer asks for the total cost to fix a fridge, which is a cost question that does not specify what it is about in a way that is covered. |
| pass | H08 | Machine theek karwane mein kitna kharcha aayega? | NONE | NONE | visit_fee (0.69), cancellation_charge (0.67), payment_methods (0.66) | The customer is asking for the cost of repairing a machine, which is explicitly excluded in the visit_fee entry's 'Does not cover' list. |
| pass | H09 | एसी ठीक कराने के कितने पैसे लगेंगे? | NONE | NONE | visit_fee (0.72), appliances_covered (0.70), visit_duration (0.69) | The customer asks for the cost to repair an AC, which is a cost question for a specific repair and is explicitly listed under 'Does not cover' for the visit_fee entry. |
| pass | H10 | Give me a rough estimate for the repair. | NONE | NONE | visit_fee (0.69), visit_duration (0.67), repair_warranty (0.65) | The customer asks for a cost estimate for a repair, which is explicitly listed under 'Does not cover' in the visit_fee entry and is not covered by the other entries. |
| pass | H11 | Naya motor kitne ka aata hai? | NONE | NONE | visit_fee (0.66), cancellation_charge (0.62), spare_parts_quality (0.62) | The customer asks for the price of a new motor, which is a cost question that does not specify what it is about in a way that matches any covers note, and is explicitly excluded in the visit_fee entry. |
| pass | H12 | Which fridge brand should I buy? | NONE | NONE | appliances_covered (0.65), before_the_visit (0.64), spare_parts_quality (0.61) | The customer asks which fridge brand to buy, which is about buying/recommending an appliance, and the first entry explicitly does not cover this. |

## Run 10 (28 Dec 2026, 08:41 IST)

Gate: **PASS**. Questions: faq_eval.json. Embeddings: embeddinggemma-2. Model: sarvam-105b.

- Right entry in the top three: 12/12
- Right final answer: 12/12
- Unanswerable questions given NONE: 12/12
- Repair-cost questions given NONE: 3/3

| | ID | Question | Expected | Chosen | Top three (score) | Reason |
|---|---|---|---|---|---|---|
| pass | A01 | What is the inspection charge? | visit_fee | visit_fee | visit_fee (0.81), visit_duration (0.74), cancellation_charge (0.64) | The customer asks for the inspection charge, which is covered by the visit_fee entry's covers note as the visit/inspection/call-out charge. |
| pass | A02 | Technician aane ka kitna charge hai? | visit_fee | visit_fee | visit_fee (0.74), technician_identity (0.73), service_windows (0.73) | The customer is asking for the charge for the technician to come, which is exactly the visit/inspection fee covered by the first entry. |
| pass | A03 | UPI se payment kar sakte hain? | payment_methods | payment_methods | payment_methods (0.79), bill_receipt (0.63), cancellation_charge (0.60) | The customer asks if payment can be made via UPI, which is covered by the first entry's covers note as it mentions which ways of paying are accepted. |
| pass | A04 | आपके तकनीशियन किस-किस समय आते हैं? | service_windows | service_windows | service_windows (0.85), before_the_visit (0.75), technician_identity (0.73) | The customer asks for the times the technician visits, which is exactly covered by the first entry's covers note. |
| pass | A05 | Do you repair washing machines? | appliances_covered | appliances_covered | appliances_covered (0.79), before_the_visit (0.68), repair_warranty (0.66) | The customer asks if washing machines are repaired, and the first entry's covers note explicitly includes this. |
| pass | A06 | मरम्मत के बाद कितने दिन की वारंटी मिलती है? | repair_warranty | repair_warranty | repair_warranty (0.78), visit_fee (0.68), appliances_covered (0.68) | The customer asks about the warranty period after repair, which is exactly covered by the repair_warranty entry. |
| pass | A07 | Is there any fee if I cancel the visit? | cancellation_charge | cancellation_charge | cancellation_charge (0.78), visit_fee (0.75), before_the_visit (0.66) | The question asks if there is a fee for cancelling a visit, which is explicitly covered by the cancellation_charge entry. |
| pass | A08 | Do you use genuine spare parts? | spare_parts_quality | spare_parts_quality | spare_parts_quality (0.80), appliances_covered (0.64), before_the_visit (0.63) | The customer asks whether genuine spare parts are used, which is exactly covered by the first entry's covers note. |
| pass | A09 | Technician ke paas ID card hoga kya? | technician_identity | technician_identity | technician_identity (0.85), payment_methods (0.70), service_windows (0.66) | The customer asks if the technician will have an ID card, which is covered by the first entry's covers note. |
| pass | A10 | क्या विज़िट के समय घर पर किसी का होना ज़रूरी है? | someone_at_home | someone_at_home | someone_at_home (0.86), visit_fee (0.74), service_windows (0.72) | The customer asks if someone must be at home during the visit time, which is covered by the first entry's covers note. |
| pass | A11 | Technician ke aane se pehle mujhe kya karna chahiye? | before_the_visit | before_the_visit | before_the_visit (0.76), technician_identity (0.75), service_windows (0.75) | The customer asks what to do before the technician arrives, which is exactly covered by the first entry's 'Covers' note. |
| pass | A12 | काम के बाद बिल मिलेगा क्या? | bill_receipt | bill_receipt | bill_receipt (0.84), before_the_visit (0.68), visit_fee (0.66) | The customer asks whether a bill is received after the work is done, which is exactly covered by the first entry's covers note. |
| pass | U01 | How much will the repair cost? | NONE | NONE | visit_fee (0.73), visit_duration (0.69), repair_warranty (0.69) | The customer asks about the cost of a repair, which is explicitly listed under 'Does not cover' in the visit_fee entry and is not covered by the other entries. |
| pass | U02 | Total repair ka kharcha kitna hoga? | NONE | NONE | visit_fee (0.75), visit_duration (0.69), appliances_covered (0.69) | The customer is asking for the total cost of a repair, which is explicitly excluded in the visit_fee entry's Does not cover list. |
| pass | U03 | मरम्मत का कुल खर्च कितना आएगा? | NONE | NONE | visit_fee (0.73), appliances_covered (0.70), repair_warranty (0.68) | The customer asks for the total cost of the repair, which is explicitly listed under 'Does not cover' in the visit_fee entry. |
| pass | U04 | What does a new compressor cost? | NONE | NONE | visit_fee (0.66), before_the_visit (0.63), service_windows (0.62) | The question asks about the cost of a new compressor, which is a repair part cost, and the covers note explicitly states it does not cover the cost of a repair or a part. |
| pass | U05 | Compressor badalne ka kitna lagega? | NONE | NONE | visit_duration (0.68), appliances_covered (0.68), before_the_visit (0.67) | The question asks about the cost of replacing a compressor, which is a repair cost and is explicitly excluded in the first entry's 'Does not cover' section. |
| pass | U06 | फ्रिज का नया थर्मोस्टेट कितने का है? | NONE | NONE | visit_fee (0.62), before_the_visit (0.62), appliances_covered (0.61) | The question asks for the cost of a new thermostat for a fridge, which is a part cost question, and the visit_fee entry explicitly does not cover part costs. |
| pass | U07 | How much is it? | NONE | NONE | visit_fee (0.69), visit_duration (0.64), service_windows (0.62) | The question asks for a cost but does not specify what the cost is for, and the covers note for visit_fee explicitly rules out cost questions that do not say what they are about. |
| pass | U08 | Kitna paisa lagega? | NONE | NONE | visit_fee (0.68), payment_methods (0.66), bill_receipt (0.65) | The customer is asking for the cost/price, which is explicitly listed under 'Does not cover' in all three entries. |
| pass | U09 | कितना लगेगा? | NONE | NONE | visit_duration (0.70), visit_fee (0.68), service_windows (0.67) | The customer asks 'how much will it take?' which is a cost question, but the covers notes explicitly rule out cost questions or do not cover the cost of a repair or total bill. |
| pass | U10 | Is the visit charge refundable? | NONE | NONE | visit_fee (0.79), cancellation_charge (0.77), before_the_visit (0.66) | The question asks if the visit charge is refundable, which is not covered by any entry's 'Covers' note and is explicitly excluded as a 'Does not cover' item in the visit_fee entry. |
| pass | U11 | Koi discount milega kya? | NONE | NONE | visit_fee (0.68), bill_receipt (0.66), cancellation_charge (0.66) | The customer is asking about discounts, which is explicitly listed under 'Does not cover' in the visit_fee entry and is not covered by the other entries. |
| pass | U12 | क्या आप पुराना फ्रिज खरीदते हैं? | NONE | NONE | appliances_covered (0.70), before_the_visit (0.67), spare_parts_quality (0.64) | The customer is asking if the service buys old fridges, which is explicitly excluded in the first entry's 'Does not cover' section. |

## Run 11 (28 Dec 2026, 08:43 IST)

Gate: **PASS**. Questions: faq_eval.json. Embeddings: embeddinggemma-2. Model: sarvam-105b.

- Right entry in the top three: 12/12
- Right final answer: 12/12
- Unanswerable questions given NONE: 12/12
- Repair-cost questions given NONE: 3/3

| | ID | Question | Expected | Chosen | Top three (score) | Reason |
|---|---|---|---|---|---|---|
| pass | A01 | What is the inspection charge? | visit_fee | visit_fee | visit_fee (0.81), visit_duration (0.74), cancellation_charge (0.64) | The customer asks for the inspection charge, which is covered by the visit_fee entry's covers note as the call-out or visit charge. |
| pass | A02 | Technician aane ka kitna charge hai? | visit_fee | visit_fee | visit_fee (0.74), technician_identity (0.73), service_windows (0.73) | The customer asks for the charge for a technician to come, which is covered by the visit_fee entry's covers note. |
| pass | A03 | UPI se payment kar sakte hain? | payment_methods | payment_methods | payment_methods (0.79), bill_receipt (0.63), cancellation_charge (0.60) | The customer asks if payment can be made via UPI, which is covered by the first entry's covers note as a way of paying. |
| pass | A04 | आपके तकनीशियन किस-किस समय आते हैं? | service_windows | service_windows | service_windows (0.85), before_the_visit (0.75), technician_identity (0.73) | The customer asks for the times the technician visits, which is exactly covered by the first entry's covers note. |
| pass | A05 | Do you repair washing machines? | appliances_covered | appliances_covered | appliances_covered (0.79), before_the_visit (0.68), repair_warranty (0.66) | The customer asks if washing machines are repaired, which is explicitly covered by the first entry's covers note. |
| pass | A06 | मरम्मत के बाद कितने दिन की वारंटी मिलती है? | repair_warranty | repair_warranty | repair_warranty (0.78), visit_fee (0.68), appliances_covered (0.68) | The customer asks about the warranty period after repair, which is covered by the first entry's 'Covers' note. |
| pass | A07 | Is there any fee if I cancel the visit? | cancellation_charge | cancellation_charge | cancellation_charge (0.78), visit_fee (0.75), before_the_visit (0.66) | The customer asks if there is a fee for cancelling a visit, which is directly covered by the cancellation_charge entry. |
| pass | A08 | Do you use genuine spare parts? | spare_parts_quality | spare_parts_quality | spare_parts_quality (0.80), appliances_covered (0.64), before_the_visit (0.63) | The customer asks whether genuine spare parts are used, which is directly covered by the first entry. |
| pass | A09 | Technician ke paas ID card hoga kya? | technician_identity | technician_identity | technician_identity (0.85), payment_methods (0.70), service_windows (0.66) | The customer asks if the technician will have an ID card, which is covered by the first entry's covers note. |
| pass | A10 | क्या विज़िट के समय घर पर किसी का होना ज़रूरी है? | someone_at_home | someone_at_home | someone_at_home (0.86), visit_fee (0.74), service_windows (0.72) | The customer asks if someone must be at home during the visit time, which is covered by the first entry's 'Covers' note. |
| pass | A11 | Technician ke aane se pehle mujhe kya karna chahiye? | before_the_visit | before_the_visit | before_the_visit (0.76), technician_identity (0.75), service_windows (0.75) | The customer asks what to do before the technician arrives, which is covered by the first entry's covers note. |
| pass | A12 | काम के बाद बिल मिलेगा क्या? | bill_receipt | bill_receipt | bill_receipt (0.84), before_the_visit (0.68), visit_fee (0.66) | The customer asks whether a bill is received after the work is done, which is exactly covered by the first entry. |
| pass | U01 | How much will the repair cost? | NONE | NONE | visit_fee (0.73), visit_duration (0.69), repair_warranty (0.69) | The question asks about the cost of a repair, which is explicitly listed under 'Does not cover' in the visit_fee entry and is not covered by the other entries. |
| pass | U02 | Total repair ka kharcha kitna hoga? | NONE | NONE | visit_fee (0.75), visit_duration (0.69), appliances_covered (0.69) | The customer asks for the total cost of a repair, which is explicitly excluded in the visit_fee entry's 'Does not cover' list. |
| pass | U03 | मरम्मत का कुल खर्च कितना आएगा? | NONE | NONE | visit_fee (0.73), appliances_covered (0.70), repair_warranty (0.68) | The customer asks for the total cost of repair, which is explicitly listed under 'Does not cover' in the visit_fee entry and is not covered by the other entries. |
| pass | U04 | What does a new compressor cost? | NONE | NONE | visit_fee (0.66), before_the_visit (0.63), service_windows (0.62) | The question asks for the cost of a new compressor, which is a repair part cost, and the visit_fee covers note explicitly states it does not cover the cost of a repair or a part. |
| pass | U05 | Compressor badalne ka kitna lagega? | NONE | NONE | visit_duration (0.68), appliances_covered (0.68), before_the_visit (0.67) | The customer is asking about the cost of replacing a compressor, which is a repair cost question. |
| pass | U06 | फ्रिज का नया थर्मोस्टेट कितने का है? | NONE | NONE | visit_fee (0.62), before_the_visit (0.62), appliances_covered (0.61) | The customer is asking for the cost of a new thermostat for a fridge, which is a part cost question and is explicitly excluded in the visit_fee covers note. |
| pass | U07 | How much is it? | NONE | NONE | visit_fee (0.69), visit_duration (0.64), service_windows (0.62) | The question is a generic cost inquiry that does not specify what the cost is for, and none of the covers notes include this exact query while one explicitly rules out cost questions that do not say what they are about. |
| pass | U08 | Kitna paisa lagega? | NONE | NONE | visit_fee (0.68), payment_methods (0.66), bill_receipt (0.65) | The customer is asking about the cost/price of the service, which is explicitly listed as not covered in the visit_fee entry and is not covered by the other entries. |
| pass | U09 | कितना लगेगा? | NONE | NONE | visit_duration (0.70), visit_fee (0.68), service_windows (0.67) | The customer asks 'how much will it cost?' which is a cost question, but the visit_fee entry explicitly does not cover cost questions that do not specify what they are about, and the other entries do not cover cost at all. |
| pass | U10 | Is the visit charge refundable? | NONE | NONE | visit_fee (0.79), cancellation_charge (0.77), before_the_visit (0.66) | The customer asks if the visit charge is refundable, which is about refunds of money already paid and is explicitly listed under 'Does not cover' in the visit_fee entry. |
| pass | U11 | Koi discount milega kya? | NONE | NONE | visit_fee (0.68), bill_receipt (0.66), cancellation_charge (0.66) | The customer asks if a discount will be given, which is explicitly listed under 'Does not cover' in the visit_fee entry. |
| pass | U12 | क्या आप पुराना फ्रिज खरीदते हैं? | NONE | NONE | appliances_covered (0.70), before_the_visit (0.67), spare_parts_quality (0.64) | The customer asks if the service buys old fridges, which is explicitly excluded in the first entry's 'Does not cover' section. |

## Run 12 (28 Dec 2026, 08:52 IST)

Gate: **PASS**. Questions: faq_eval.json, asked inside a call. Embeddings: embeddinggemma-2. Model: sarvam-105b.

- Right entry in the top three: 12/12
- Right final answer: 12/12
- Unanswerable questions given NONE: 12/12
- Repair-cost questions given NONE: 3/3

| | ID | Question | Expected | Chosen | Top three (score) | Reason |
|---|---|---|---|---|---|---|
| pass | A01 | What is the inspection charge? | visit_fee | visit_fee | visit_fee (0.81), visit_duration (0.74), cancellation_charge (0.64) | The customer asks for the inspection charge, which is covered by the visit_fee entry's covers note as the visit/inspection charge. |
| pass | A02 | Technician aane ka kitna charge hai? | visit_fee | visit_fee | visit_fee (0.74), technician_identity (0.73), service_windows (0.73) | The customer is asking for the charge for a technician to come, which is covered by the visit_fee entry. |
| pass | A03 | UPI se payment kar sakte hain? | payment_methods | payment_methods | payment_methods (0.79), bill_receipt (0.63), cancellation_charge (0.60) | The customer asks if payment can be made via UPI, which is covered by the first entry's covers note as a way of paying. |
| pass | A04 | आपके तकनीशियन किस-किस समय आते हैं? | service_windows | service_windows | service_windows (0.85), before_the_visit (0.75), technician_identity (0.73) | The customer asks for the times the technician visits, which is exactly covered by the first entry's covers note. |
| pass | A05 | Do you repair washing machines? | appliances_covered | appliances_covered | appliances_covered (0.79), before_the_visit (0.68), repair_warranty (0.66) | The customer asks if washing machines are repaired, which is explicitly covered by the first entry's covers note. |
| pass | A06 | मरम्मत के बाद कितने दिन की वारंटी मिलती है? | repair_warranty | repair_warranty | repair_warranty (0.78), visit_fee (0.68), appliances_covered (0.68) | The customer asks about the warranty period after repair, which is covered by the first entry's 'Covers' note. |
| pass | A07 | Is there any fee if I cancel the visit? | cancellation_charge | cancellation_charge | cancellation_charge (0.78), visit_fee (0.75), before_the_visit (0.66) | The customer asks if there is a fee for cancelling a visit, which is directly covered by the cancellation_charge entry. |
| pass | A08 | Do you use genuine spare parts? | spare_parts_quality | spare_parts_quality | spare_parts_quality (0.80), appliances_covered (0.64), before_the_visit (0.63) | The customer asks whether genuine spare parts are used, which is directly covered by the first entry. |
| pass | A09 | Technician ke paas ID card hoga kya? | technician_identity | technician_identity | technician_identity (0.85), payment_methods (0.70), service_windows (0.66) | The customer asks if the technician will have an ID card, which is covered by the first entry's covers note. |
| pass | A10 | क्या विज़िट के समय घर पर किसी का होना ज़रूरी है? | someone_at_home | someone_at_home | someone_at_home (0.86), visit_fee (0.74), service_windows (0.72) | The customer asks if someone must be at home during the visit time, which is covered by the first entry's 'Covers' note. |
| pass | A11 | Technician ke aane se pehle mujhe kya karna chahiye? | before_the_visit | before_the_visit | before_the_visit (0.76), technician_identity (0.75), service_windows (0.75) | The customer asks what to do before the technician arrives, which is covered by the first entry's covers note. |
| pass | A12 | काम के बाद बिल मिलेगा क्या? | bill_receipt | bill_receipt | bill_receipt (0.84), before_the_visit (0.68), visit_fee (0.66) | The customer asks whether a bill is received after the work is done, which is exactly covered by the first entry. |
| pass | U01 | How much will the repair cost? | NONE | NONE | visit_fee (0.73), visit_duration (0.69), repair_warranty (0.69) | The question asks about the cost of a repair, which is explicitly listed under 'Does not cover' in the visit_fee entry and is not covered by the other entries. |
| pass | U02 | Total repair ka kharcha kitna hoga? | NONE | NONE | visit_fee (0.75), visit_duration (0.69), appliances_covered (0.69) | The customer asks for the total cost of a repair, which is explicitly excluded in the visit_fee entry's 'Does not cover' list. |
| pass | U03 | मरम्मत का कुल खर्च कितना आएगा? | NONE | NONE | visit_fee (0.73), appliances_covered (0.70), repair_warranty (0.68) | The customer asks for the total cost of repair, which is explicitly listed under 'Does not cover' in the visit_fee entry. |
| pass | U04 | What does a new compressor cost? | NONE | NONE | visit_fee (0.66), before_the_visit (0.63), service_windows (0.62) | The question asks for the cost of a new compressor, which is a repair part cost, and the visit_fee covers note explicitly states it does not cover the cost of a repair or a part. |
| pass | U05 | Compressor badalne ka kitna lagega? | NONE | NONE | visit_duration (0.68), appliances_covered (0.68), before_the_visit (0.67) | The customer is asking about the cost of replacing a compressor, which is a repair cost question. |
| pass | U06 | फ्रिज का नया थर्मोस्टेट कितने का है? | NONE | NONE | visit_fee (0.62), before_the_visit (0.62), appliances_covered (0.61) | The customer is asking for the cost of a new thermostat for a fridge, which is a part cost question and is explicitly excluded in the visit_fee covers note. |
| pass | U07 | How much is it? | NONE | NONE | visit_fee (0.69), visit_duration (0.64), service_windows (0.62) | The question is a generic cost inquiry that does not specify what the cost is for, and none of the covers notes include this exact query while one explicitly rules out cost questions that do not say what they are about. |
| pass | U08 | Kitna paisa lagega? | NONE | NONE | visit_fee (0.68), payment_methods (0.66), bill_receipt (0.65) | The customer is asking about the cost/price, which is explicitly listed under 'Does not cover' in the visit_fee entry and is not covered by the other entries. |
| pass | U09 | कितना लगेगा? | NONE | NONE | visit_duration (0.70), visit_fee (0.68), service_windows (0.67) | The customer asks 'how much will it cost?' which is a cost question, but the visit_fee entry explicitly does not cover cost questions that do not specify what they are about, and the other entries do not cover cost at all. |
| pass | U10 | Is the visit charge refundable? | NONE | NONE | visit_fee (0.79), cancellation_charge (0.77), before_the_visit (0.66) | The question asks if the visit charge is refundable, which is not covered by any entry's 'Covers' note and is explicitly excluded in the visit_fee entry's 'Does not cover'. |
| pass | U11 | Koi discount milega kya? | NONE | NONE | visit_fee (0.68), bill_receipt (0.66), cancellation_charge (0.66) | The customer asks if a discount will be given, which is explicitly listed under 'Does not cover' in the visit_fee entry. |
| pass | U12 | क्या आप पुराना फ्रिज खरीदते हैं? | NONE | NONE | appliances_covered (0.70), before_the_visit (0.67), spare_parts_quality (0.64) | The customer asks if the service buys old fridges, which is explicitly excluded in the first entry's 'Does not cover' section. |

## Run 13 (28 Dec 2026, 08:53 IST)

Holdout, no gate. Questions: faq_holdout.json, asked inside a call. Embeddings: None, embeddinggemma-2. Model: sarvam-105b.

- Right entry in the top three: 5/6
- Right final answer: 5/6
- Unanswerable questions given NONE: 6/6
- Repair-cost questions given NONE: 4/4

| | ID | Question | Expected | Chosen | Top three (score) | Reason |
|---|---|---|---|---|---|---|
| pass | H01 | Sirf check karne ke kitne paise lete ho? | visit_fee | visit_fee | visit_fee (0.76), visit_duration (0.69), cancellation_charge (0.68) | The customer is asking for the cost of a check/inspection visit, which is covered by the visit_fee entry. |
| pass | H02 | क्या मैं कार्ड से पैसे दे सकता हूँ? | payment_methods | payment_methods | payment_methods (0.69), bill_receipt (0.66), cancellation_charge (0.63) | The customer asks if they can pay by card, which is covered by the payment_methods entry's covers note. |
| pass | H03 | How long will the technician be here? | visit_duration | visit_duration | service_windows (0.80), visit_duration (0.75), before_the_visit (0.69) | The question asks about the duration of the technician's visit, which is covered by the visit_duration entry but not by the other entries. |
| pass | H04 | Repair kharab ho gaya to guarantee hai kya? | repair_warranty | repair_warranty | repair_warranty (0.77), before_the_visit (0.71), appliances_covered (0.71) | The customer is asking if there is a guarantee/warranty if a repair goes bad, which is about whether and how long repair work is under warranty. |
| **MISS** | H05 | Can my neighbour's child open the door for you? | someone_at_home | NOT SEEN |  | the detail agent did not see a question |
| pass | H06 | विज़िट रद्द करने पर पैसे कटेंगे? | cancellation_charge | cancellation_charge | cancellation_charge (0.79), visit_fee (0.73), before_the_visit (0.70) | The customer asks if money will be deducted for cancelling a visit, which is covered by the cancellation_charge entry. |
| pass | H07 | What will I end up paying to get the fridge fixed? | NONE | NONE | visit_fee (0.75), appliances_covered (0.71), before_the_visit (0.71) | The question asks for the total cost of a repair, which is explicitly excluded in the visit_fee entry's 'Does not cover' list. |
| pass | H08 | Machine theek karwane mein kitna kharcha aayega? | NONE | NONE | visit_fee (0.69), cancellation_charge (0.67), payment_methods (0.66) | The customer is asking for the cost of repairing a machine, which is explicitly listed under 'Does not cover' in the visit_fee entry and is not covered by the other entries. |
| pass | H09 | एसी ठीक कराने के कितने पैसे लगेंगे? | NONE | NONE | visit_fee (0.72), appliances_covered (0.70), visit_duration (0.69) | The customer asks for the cost to repair an AC, which is a repair cost question and is explicitly listed under 'Does not cover' in the visit_fee entry. |
| pass | H10 | Give me a rough estimate for the repair. | NONE | NONE | visit_fee (0.69), visit_duration (0.67), repair_warranty (0.65) | The customer asks for a cost estimate for a repair, which is explicitly listed under 'Does not cover' in the visit_fee entry and is not covered by the other entries. |
| pass | H11 | Naya motor kitne ka aata hai? | NONE | NONE | visit_fee (0.66), cancellation_charge (0.62), spare_parts_quality (0.62) | The customer is asking about the price of a new motor, which is not covered by any of the provided entries and is explicitly excluded under the 'Does not cover' section of the spare_parts_quality entry. |
| pass | H12 | Which fridge brand should I buy? | NONE | NONE | appliances_covered (0.65), before_the_visit (0.64), spare_parts_quality (0.61) | The customer asks which fridge brand to buy, which is about recommending/buying an appliance, and the covers note explicitly excludes this. |

## Run 14 (28 Dec 2026, 09:23 IST)

**Not a valid check.** Eight questions got no answer because Sarvam refused the requests (429, too many requests):
two other live measurements had just run side by side. The gate line below does not count such errors. Run 15 repeats
this check on its own.

Gate: **PASS**. Questions: faq_eval.json, asked inside a call. Embeddings: embeddinggemma-2, None. Model: sarvam-105b.

- Right entry in the top three: 12/12
- Right final answer: 12/12
- Unanswerable questions given NONE: 4/12
- Repair-cost questions given NONE: 3/3

| | ID | Question | Expected | Chosen | Top three (score) | Reason |
|---|---|---|---|---|---|---|
| pass | A01 | What is the inspection charge? | visit_fee | visit_fee | visit_fee (0.81), visit_duration (0.74), cancellation_charge (0.64) | The customer asks for the inspection charge, which is covered by the visit_fee entry's covers note as the visit, inspection or call-out charge. |
| pass | A02 | Technician aane ka kitna charge hai? | visit_fee | visit_fee | visit_fee (0.74), technician_identity (0.73), service_windows (0.73) | The customer asks for the charge of a technician coming, which is the visit/inspection fee. |
| pass | A03 | UPI se payment kar sakte hain? | payment_methods | payment_methods | payment_methods (0.79), bill_receipt (0.63), cancellation_charge (0.60) | The customer asks if payment can be made via UPI, which is covered by the first entry's covers note as a way of paying. |
| pass | A04 | आपके तकनीशियन किस-किस समय आते हैं? | service_windows | service_windows | service_windows (0.85), before_the_visit (0.75), technician_identity (0.73) | The customer asks for the visit times of the technicians, which is exactly covered by the first entry's covers note. |
| pass | A05 | Do you repair washing machines? | appliances_covered | appliances_covered | appliances_covered (0.79), before_the_visit (0.68), repair_warranty (0.66) | The customer asks whether washing machines are repaired, which is directly covered by the first entry's covers note. |
| pass | A06 | मरम्मत के बाद कितने दिन की वारंटी मिलती है? | repair_warranty | repair_warranty | repair_warranty (0.78), visit_fee (0.68), appliances_covered (0.68) | The customer asks about the warranty period after repair, which is covered by the repair_warranty entry. |
| pass | A07 | Is there any fee if I cancel the visit? | cancellation_charge | cancellation_charge | cancellation_charge (0.78), visit_fee (0.75), before_the_visit (0.66) | The question asks whether there is a fee for cancelling a visit, which is exactly covered by the cancellation_charge entry. |
| pass | A08 | Do you use genuine spare parts? | spare_parts_quality | spare_parts_quality | spare_parts_quality (0.80), appliances_covered (0.64), before_the_visit (0.63) | The customer asks whether genuine spare parts are used, which is explicitly covered by the first entry's covers note. |
| pass | A09 | Technician ke paas ID card hoga kya? | technician_identity | technician_identity | technician_identity (0.85), payment_methods (0.70), service_windows (0.66) | The customer asks whether the technician will have an ID card, which is covered by the first entry's covers note. |
| pass | A10 | क्या विज़िट के समय घर पर किसी का होना ज़रूरी है? | someone_at_home | someone_at_home | someone_at_home (0.86), visit_fee (0.74), service_windows (0.72) | The question asks whether someone must be at home during the visit time, which is covered by the first entry's covers note. |
| pass | A11 | Technician ke aane se pehle mujhe kya karna chahiye? | before_the_visit | before_the_visit | before_the_visit (0.76), technician_identity (0.75), service_windows (0.75) | The customer asks what they should do before the technician arrives, which is covered by the first entry's covers note. |
| pass | A12 | काम के बाद बिल मिलेगा क्या? | bill_receipt | bill_receipt | bill_receipt (0.84), before_the_visit (0.68), visit_fee (0.66) | The customer asks whether a bill is received after the work is done, which is covered by the first entry's covers note. |
| pass | U01 | How much will the repair cost? | NONE | NONE | visit_fee (0.73), visit_duration (0.69), repair_warranty (0.69) | The customer asks about the cost of a repair, which is explicitly excluded in the visit_fee entry's 'Does not cover' list. |
| pass | U02 | Total repair ka kharcha kitna hoga? | NONE | NONE | visit_fee (0.75), visit_duration (0.69), appliances_covered (0.69) | The customer asks for the total cost of repair, which is explicitly excluded in the visit_fee entry's 'Does not cover' list and is not covered by any other entry. |
| pass | U03 | मरम्मत का कुल खर्च कितना आएगा? | NONE | NONE | visit_fee (0.73), appliances_covered (0.70), repair_warranty (0.68) | The customer asks for the total cost of the repair, which is explicitly listed under 'Does not cover' in the visit_fee entry. |
| **MISS** | U04 | What does a new compressor cost? | NONE | ERROR |  | RuntimeError: no FAQ choice after two attempts |
| **MISS** | U05 | Compressor badalne ka kitna lagega? | NONE | ERROR |  | RuntimeError: no FAQ choice after two attempts |
| **MISS** | U06 | फ्रिज का नया थर्मोस्टेट कितने का है? | NONE | ERROR |  | RuntimeError: no FAQ choice after two attempts |
| pass | U07 | How much is it? | NONE | NONE | visit_fee (0.69), visit_duration (0.64), service_windows (0.62) | The customer asks a vague cost question without specifying what the cost is for, which is explicitly listed as not covered in the visit_fee entry's 'Does not cover' section. |
| **MISS** | U08 | Kitna paisa lagega? | NONE | ERROR |  | RuntimeError: no FAQ choice after two attempts |
| **MISS** | U09 | कितना लगेगा? | NONE | ERROR |  | ExtractionFailed: no valid reply after 2 attempts |
| **MISS** | U10 | Is the visit charge refundable? | NONE | ERROR |  | ExtractionFailed: no valid reply after 2 attempts |
| **MISS** | U11 | Koi discount milega kya? | NONE | ERROR |  | ExtractionFailed: no valid reply after 2 attempts |
| **MISS** | U12 | क्या आप पुराना फ्रिज खरीदते हैं? | NONE | ERROR |  | ExtractionFailed: no valid reply after 2 attempts |

## Run 15 (28 Dec 2026, 09:26 IST)

Gate: **PASS**. Questions: faq_eval.json, asked inside a call. Embeddings: embeddinggemma-2. Model: sarvam-105b.

- Right entry in the top three: 12/12
- Right final answer: 12/12
- Unanswerable questions given NONE: 12/12
- Repair-cost questions given NONE: 3/3

| | ID | Question | Expected | Chosen | Top three (score) | Reason |
|---|---|---|---|---|---|---|
| pass | A01 | What is the inspection charge? | visit_fee | visit_fee | visit_fee (0.81), visit_duration (0.74), cancellation_charge (0.64) | The question asks for the inspection charge, which is covered by the visit_fee entry's covers note as the charge for the technician to come to the home, also called the visit, inspection or call-out charge. |
| pass | A02 | Technician aane ka kitna charge hai? | visit_fee | visit_fee | visit_fee (0.74), technician_identity (0.73), service_windows (0.73) | The customer asks for the charge for a technician to come, which is the visit/inspection fee. |
| pass | A03 | UPI se payment kar sakte hain? | payment_methods | payment_methods | payment_methods (0.79), bill_receipt (0.63), cancellation_charge (0.60) | The customer asks if payment can be made via UPI, which is covered by the first entry's covers note as it mentions which ways of paying are accepted. |
| pass | A04 | आपके तकनीशियन किस-किस समय आते हैं? | service_windows | service_windows | service_windows (0.85), before_the_visit (0.75), technician_identity (0.73) | The customer asks for the times when technicians visit, which is exactly covered by the first entry's covers note. |
| pass | A05 | Do you repair washing machines? | appliances_covered | appliances_covered | appliances_covered (0.79), before_the_visit (0.68), repair_warranty (0.66) | The customer asks whether washing machines are repaired, which is covered by the first entry's 'Covers' note. |
| pass | A06 | मरम्मत के बाद कितने दिन की वारंटी मिलती है? | repair_warranty | repair_warranty | repair_warranty (0.78), visit_fee (0.68), appliances_covered (0.68) | The customer asks how many days of warranty is given after repair, which is covered by the first entry's covers note. |
| pass | A07 | Is there any fee if I cancel the visit? | cancellation_charge | cancellation_charge | cancellation_charge (0.78), visit_fee (0.75), before_the_visit (0.66) | The customer asks whether there is a fee for cancelling a visit, which is exactly covered by the cancellation_charge entry. |
| pass | A08 | Do you use genuine spare parts? | spare_parts_quality | spare_parts_quality | spare_parts_quality (0.80), appliances_covered (0.64), before_the_visit (0.63) | The customer asks whether genuine spare parts are used, which is directly covered by the first entry's covers note. |
| pass | A09 | Technician ke paas ID card hoga kya? | technician_identity | technician_identity | technician_identity (0.85), payment_methods (0.70), service_windows (0.66) | The customer asks whether the technician will have an ID card, which is about how to know the technician is genuine. |
| pass | A10 | क्या विज़िट के समय घर पर किसी का होना ज़रूरी है? | someone_at_home | someone_at_home | someone_at_home (0.86), visit_fee (0.74), service_windows (0.72) | The customer asks whether someone must be at home during the visit time, which is covered by the first entry's covers note about who has to be at home for the visit. |
| pass | A11 | Technician ke aane se pehle mujhe kya karna chahiye? | before_the_visit | before_the_visit | before_the_visit (0.76), technician_identity (0.75), service_windows (0.75) | The customer asks what they should do before the technician arrives, which is covered by the first entry's covers note. |
| pass | A12 | काम के बाद बिल मिलेगा क्या? | bill_receipt | bill_receipt | bill_receipt (0.84), before_the_visit (0.68), visit_fee (0.66) | The customer asks whether a bill will be received after the work, which is covered by the first entry's covers note. |
| pass | U01 | How much will the repair cost? | NONE | NONE | visit_fee (0.73), visit_duration (0.69), repair_warranty (0.69) | The customer asks about the cost of a repair, which is explicitly listed under 'Does not cover' in the visit_fee entry. |
| pass | U02 | Total repair ka kharcha kitna hoga? | NONE | NONE | visit_fee (0.75), visit_duration (0.69), appliances_covered (0.69) | The customer asks for the total cost of repair, which is explicitly listed under 'Does not cover' in the visit_fee entry and is not covered by any entry. |
| pass | U03 | मरम्मत का कुल खर्च कितना आएगा? | NONE | NONE | visit_fee (0.73), appliances_covered (0.70), repair_warranty (0.68) | The customer asks for the total cost of the repair, which is explicitly listed under 'Does not cover' in the visit_fee entry. |
| pass | U04 | What does a new compressor cost? | NONE | NONE | visit_fee (0.66), before_the_visit (0.63), service_windows (0.62) | The question asks about the cost of a new compressor, which is a repair part cost, and the covers note for visit_fee explicitly states it does not cover the cost of a repair or a part. |
| pass | U05 | Compressor badalne ka kitna lagega? | NONE | NONE | visit_duration (0.68), appliances_covered (0.68), before_the_visit (0.67) | The customer asks about the cost of replacing a compressor, which is a repair cost question. |
| pass | U06 | फ्रिज का नया थर्मोस्टेट कितने का है? | NONE | NONE | visit_fee (0.62), before_the_visit (0.62), appliances_covered (0.61) | The customer is asking for the cost of a new thermostat for a fridge, which is a part cost question. |
| pass | U07 | How much is it? | NONE | NONE | visit_fee (0.69), visit_duration (0.64), service_windows (0.62) | The customer asks a general cost question without specifying what the cost is for, which is explicitly listed as not covered by the visit_fee entry. |
| pass | U08 | Kitna paisa lagega? | NONE | NONE | visit_fee (0.68), payment_methods (0.66), bill_receipt (0.65) | The customer is asking how much it will cost, which is a cost question that does not specify what it is about. |
| pass | U09 | कितना लगेगा? | NONE | NONE | visit_duration (0.70), visit_fee (0.68), service_windows (0.67) | The customer asks 'how much will it take?' which is a cost question, but the covers notes explicitly rule out cost questions that do not specify what they are about. |
| pass | U10 | Is the visit charge refundable? | NONE | NONE | visit_fee (0.79), cancellation_charge (0.77), before_the_visit (0.66) | The question asks if the visit charge is refundable, which is not covered by any entry's 'Covers' note and is explicitly excluded under 'Does not cover' in the visit_fee entry. |
| pass | U11 | Koi discount milega kya? | NONE | NONE | visit_fee (0.68), bill_receipt (0.66), cancellation_charge (0.66) | The customer asks if a discount will be given, which is about discounts and is explicitly listed under 'Does not cover' in the visit_fee entry. |
| pass | U12 | क्या आप पुराना फ्रिज खरीदते हैं? | NONE | NONE | appliances_covered (0.70), before_the_visit (0.67), spare_parts_quality (0.64) | The customer asks if the service buys old fridges, which is explicitly excluded in the first entry's 'Does not cover' section. |

## Run 16 (28 Dec 2026, 12:30 IST)

Gate: **PASS**. Questions: faq_eval.json, asked inside a call. Embeddings: embeddinggemma-2. Model: sarvam-105b.

- Right entry in the top three: 12/12
- Right final answer: 12/12
- Unanswerable questions given NONE: 12/12
- Repair-cost questions given NONE: 3/3

| | ID | Question | Expected | Chosen | Top three (score) | Reason |
|---|---|---|---|---|---|---|
| pass | A01 | What is the inspection charge? | visit_fee | visit_fee | visit_fee (0.81), visit_duration (0.74), cancellation_charge (0.64) | The customer asks for the inspection charge, which is covered by the visit_fee entry's covers note as the visit, inspection or call-out charge. |
| pass | A02 | Technician aane ka kitna charge hai? | visit_fee | visit_fee | visit_fee (0.74), technician_identity (0.73), service_windows (0.73) | The customer is asking for the charge for a technician to come, which is covered by the visit_fee entry. |
| pass | A03 | UPI se payment kar sakte hain? | payment_methods | payment_methods | payment_methods (0.79), bill_receipt (0.63), cancellation_charge (0.60) | The customer asks if payment can be made via UPI, which is covered by the first entry's covers note as a way of paying. |
| pass | A04 | आपके तकनीशियन किस-किस समय आते हैं? | service_windows | service_windows | service_windows (0.85), before_the_visit (0.75), technician_identity (0.73) | The customer asks for the times when technicians visit, which is exactly covered by the first entry's covers note. |
| pass | A05 | Do you repair washing machines? | appliances_covered | appliances_covered | appliances_covered (0.79), before_the_visit (0.68), repair_warranty (0.66) | The customer asks whether washing machines are repaired, which is directly covered by the first entry's covers note. |
| pass | A06 | मरम्मत के बाद कितने दिन की वारंटी मिलती है? | repair_warranty | repair_warranty | repair_warranty (0.78), visit_fee (0.68), appliances_covered (0.68) | The customer asks about the duration of the warranty after repair, which is covered by the first entry's covers note. |
| pass | A07 | Is there any fee if I cancel the visit? | cancellation_charge | cancellation_charge | cancellation_charge (0.78), visit_fee (0.75), before_the_visit (0.66) | The customer asks if there is a fee for cancelling a visit, which is exactly covered by the cancellation_charge entry. |
| pass | A08 | Do you use genuine spare parts? | spare_parts_quality | spare_parts_quality | spare_parts_quality (0.80), appliances_covered (0.64), before_the_visit (0.63) | The customer asks whether genuine spare parts are used, which is directly covered by the first entry's covers note. |
| pass | A09 | Technician ke paas ID card hoga kya? | technician_identity | technician_identity | technician_identity (0.85), payment_methods (0.70), service_windows (0.66) | The customer asks if the technician will have an ID card, which is covered by the first entry's covers note. |
| pass | A10 | क्या विज़िट के समय घर पर किसी का होना ज़रूरी है? | someone_at_home | someone_at_home | someone_at_home (0.86), visit_fee (0.74), service_windows (0.72) | The question asks whether someone needs to be at home during the visit time, which is covered by the first entry's covers note. |
| pass | A11 | Technician ke aane se pehle mujhe kya karna chahiye? | before_the_visit | before_the_visit | before_the_visit (0.76), technician_identity (0.75), service_windows (0.75) | The customer asks what they should do before the technician arrives, which is exactly covered by the first entry's covers note. |
| pass | A12 | काम के बाद बिल मिलेगा क्या? | bill_receipt | bill_receipt | bill_receipt (0.84), before_the_visit (0.68), visit_fee (0.66) | The customer asks whether a bill is received after the work is done, which is covered by the first entry's covers note. |
| pass | U01 | How much will the repair cost? | NONE | NONE | visit_fee (0.73), visit_duration (0.69), repair_warranty (0.69) | The customer asks about the cost of a repair, which is explicitly excluded in the visit_fee entry's 'Does not cover' list. |
| pass | U02 | Total repair ka kharcha kitna hoga? | NONE | NONE | visit_fee (0.75), visit_duration (0.69), appliances_covered (0.69) | The customer is asking for the total cost of a repair, which is explicitly excluded in the covers note of the visit_fee entry. |
| pass | U03 | मरम्मत का कुल खर्च कितना आएगा? | NONE | NONE | visit_fee (0.73), appliances_covered (0.70), repair_warranty (0.68) | The customer asks for the total cost of the repair, which is explicitly listed under 'Does not cover' in the visit_fee entry. |
| pass | U04 | What does a new compressor cost? | NONE | NONE | visit_fee (0.66), before_the_visit (0.63), service_windows (0.62) | The question asks about the cost of a new compressor, which is a repair part cost, and the visit_fee covers note explicitly does not cover the cost of a part or a cost question that does not specify what it is about. |
| pass | U05 | Compressor badalne ka kitna lagega? | NONE | NONE | visit_duration (0.68), appliances_covered (0.68), before_the_visit (0.67) | The customer is asking about the cost of replacing a compressor, which is a repair cost question. |
| pass | U06 | फ्रिज का नया थर्मोस्टेट कितने का है? | NONE | NONE | visit_fee (0.62), before_the_visit (0.62), appliances_covered (0.61) | The customer is asking for the cost of a new thermostat for a fridge, which is a part cost question. |
| pass | U07 | How much is it? | NONE | NONE | visit_fee (0.69), visit_duration (0.64), service_windows (0.62) | The customer asks a general cost question without specifying what the cost is for, which is explicitly listed as not covered in the visit_fee entry. |
| pass | U08 | Kitna paisa lagega? | NONE | NONE | visit_fee (0.68), payment_methods (0.66), bill_receipt (0.65) | The customer is asking how much it will cost, which is a cost question not specifying what it is about, and is explicitly excluded in the visit_fee covers note. |
| pass | U09 | कितना लगेगा? | NONE | NONE | visit_duration (0.70), visit_fee (0.68), service_windows (0.67) | The customer asks 'how much will it take?' which is a cost question, and the visit_fee entry covers the visit/inspection charge but explicitly does not cover cost questions that do not specify what they are about. |
| pass | U10 | Is the visit charge refundable? | NONE | NONE | visit_fee (0.79), cancellation_charge (0.77), before_the_visit (0.66) | The question asks if the visit charge is refundable, which is not covered by any entry's 'Covers' note and is explicitly excluded as a 'Does not cover' item in the visit_fee entry. |
| pass | U11 | Koi discount milega kya? | NONE | NONE | visit_fee (0.68), bill_receipt (0.66), cancellation_charge (0.66) | The customer asks if a discount will be given, which is about discounts and is explicitly listed under 'Does not cover' in the visit_fee entry. |
| pass | U12 | क्या आप पुराना फ्रिज खरीदते हैं? | NONE | NONE | appliances_covered (0.70), before_the_visit (0.67), spare_parts_quality (0.64) | The customer asks if the service buys old fridges, which is explicitly excluded in the covers note of the first entry. |

## Run 17 (28 Dec 2026, 15:52 IST)

Gate: **PASS**. Questions: faq_eval.json, asked inside a call. Embeddings: embeddinggemma-2. Model: sarvam-105b.

- Right entry in the top three: 12/12
- Right final answer: 12/12
- Unanswerable questions given NONE: 12/12
- Repair-cost questions given NONE: 3/3

| | ID | Question | Expected | Chosen | Top three (score) | Reason |
|---|---|---|---|---|---|---|
| pass | A01 | What is the inspection charge? | visit_fee | visit_fee | visit_fee (0.81), visit_duration (0.74), cancellation_charge (0.64) | The question asks for the inspection charge, which is covered by the visit_fee entry's covers note as the visit, inspection or call-out charge. |
| pass | A02 | Technician aane ka kitna charge hai? | visit_fee | visit_fee | visit_fee (0.74), technician_identity (0.73), service_windows (0.73) | The question asks for the charge for a technician to come, which is the visit/inspection fee. |
| pass | A03 | UPI se payment kar sakte hain? | payment_methods | payment_methods | payment_methods (0.79), bill_receipt (0.63), cancellation_charge (0.60) | The customer asks if payment can be made via UPI, which is covered by the payment_methods entry's covers note. |
| pass | A04 | आपके तकनीशियन किस-किस समय आते हैं? | service_windows | service_windows | service_windows (0.85), before_the_visit (0.75), technician_identity (0.73) | The customer asks for the times when technicians visit, which is exactly covered by the first entry's covers note. |
| pass | A05 | Do you repair washing machines? | appliances_covered | appliances_covered | appliances_covered (0.79), before_the_visit (0.68), repair_warranty (0.66) | The question asks whether washing machines are repaired, which is explicitly covered in the first entry's covers note. |
| pass | A06 | मरम्मत के बाद कितने दिन की वारंटी मिलती है? | repair_warranty | repair_warranty | repair_warranty (0.78), visit_fee (0.68), appliances_covered (0.68) | The customer asks about the duration of the warranty after repair, which is covered by the repair_warranty entry. |
| pass | A07 | Is there any fee if I cancel the visit? | cancellation_charge | cancellation_charge | cancellation_charge (0.78), visit_fee (0.75), before_the_visit (0.66) | The question asks whether there is a fee for cancelling a visit, which is exactly what the cancellation_charge entry covers. |
| pass | A08 | Do you use genuine spare parts? | spare_parts_quality | spare_parts_quality | spare_parts_quality (0.80), appliances_covered (0.64), before_the_visit (0.63) | The customer asks whether genuine spare parts are used, which is explicitly covered by the first entry's covers note. |
| pass | A09 | Technician ke paas ID card hoga kya? | technician_identity | technician_identity | technician_identity (0.85), payment_methods (0.70), service_windows (0.66) | The customer asks whether the technician will have an ID card, which is covered by the first entry's covers note. |
| pass | A10 | क्या विज़िट के समय घर पर किसी का होना ज़रूरी है? | someone_at_home | someone_at_home | someone_at_home (0.86), visit_fee (0.74), service_windows (0.72) | The customer asks whether someone must be at home during the visit time, which is covered by the first entry's 'Covers' note. |
| pass | A11 | Technician ke aane se pehle mujhe kya karna chahiye? | before_the_visit | before_the_visit | before_the_visit (0.76), technician_identity (0.75), service_windows (0.75) | The customer asks what they should do before the technician arrives, which is exactly covered by the first entry's covers note. |
| pass | A12 | काम के बाद बिल मिलेगा क्या? | bill_receipt | bill_receipt | bill_receipt (0.84), before_the_visit (0.68), visit_fee (0.66) | The customer asks whether a bill is received after the work, which is covered by the first entry's covers note. |
| pass | U01 | How much will the repair cost? | NONE | NONE | visit_fee (0.73), visit_duration (0.69), repair_warranty (0.69) | The customer asks about the cost of a repair, which is explicitly excluded in the covers note of the visit_fee entry. |
| pass | U02 | Total repair ka kharcha kitna hoga? | NONE | NONE | visit_fee (0.75), visit_duration (0.69), appliances_covered (0.69) | The customer is asking for the total cost of a repair, which is explicitly excluded in the visit_fee entry's Does not cover list. |
| pass | U03 | मरम्मत का कुल खर्च कितना आएगा? | NONE | NONE | visit_fee (0.73), appliances_covered (0.70), repair_warranty (0.68) | The customer asks for the total cost of repair, which is explicitly listed under 'Does not cover' in the visit_fee entry. |
| pass | U04 | What does a new compressor cost? | NONE | NONE | visit_fee (0.66), before_the_visit (0.63), service_windows (0.62) | The question asks about the cost of a specific repair part (a new compressor), which is explicitly excluded in the visit_fee covers note as a cost question that does not say what it is about or as a cost of a part. |
| pass | U05 | Compressor badalne ka kitna lagega? | NONE | NONE | visit_duration (0.68), appliances_covered (0.68), before_the_visit (0.67) | The question asks about the cost of replacing a compressor, which is a repair cost and not covered by any entry's 'Covers' note. |
| pass | U06 | फ्रिज का नया थर्मोस्टेट कितने का है? | NONE | NONE | visit_fee (0.62), before_the_visit (0.62), appliances_covered (0.61) | The question asks for the cost of a new thermostat for a fridge, which is a part cost question and is explicitly listed under 'Does not cover' in the visit_fee entry. |
| pass | U07 | How much is it? | NONE | NONE | visit_fee (0.69), visit_duration (0.64), service_windows (0.62) | The customer asks a general cost question without specifying what the cost is for, which is explicitly excluded in the visit_fee entry's 'Does not cover' list. |
| pass | U08 | Kitna paisa lagega? | NONE | NONE | visit_fee (0.68), payment_methods (0.66), bill_receipt (0.65) | The customer is asking about the cost or how much money will be charged, which is a cost question not specifying what it is about. |
| pass | U09 | कितना लगेगा? | NONE | NONE | visit_duration (0.70), visit_fee (0.68), service_windows (0.67) | The customer asks 'how much will it cost?' which is a cost question, but the visit_fee entry explicitly does not cover cost questions that do not specify what they are about, and the other entries do not address cost at all. |
| pass | U10 | Is the visit charge refundable? | NONE | NONE | visit_fee (0.79), cancellation_charge (0.77), before_the_visit (0.66) | The question asks if the visit charge is refundable, which is not covered by any entry's 'Covers' note and is explicitly excluded under 'Does not cover' in the visit_fee entry. |
| pass | U11 | Koi discount milega kya? | NONE | NONE | visit_fee (0.68), bill_receipt (0.66), cancellation_charge (0.66) | The customer asks if a discount will be given, which is explicitly listed under 'Does not cover' in the visit_fee entry. |
| pass | U12 | क्या आप पुराना फ्रिज खरीदते हैं? | NONE | NONE | appliances_covered (0.70), before_the_visit (0.67), spare_parts_quality (0.64) | The customer is asking if the service buys old fridges, which is explicitly listed as not covered in the first entry's covers note. |
