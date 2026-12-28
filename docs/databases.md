# Databases

The output below is real. It comes from the demo day played with the live AI
(`python -m shramii.cli day --live`). All customers are made up.

## 1. Table schema (PostgreSQL)

One row in `schedule` is one technician at one time. It can hold one visit, so a slot cannot be booked twice.
The same schema is in [sql/schema.sql](../sql/schema.sql).

```sql
-- Tables from SPEC.md section 5. The caller selects the schema (search_path) first.
CREATE TABLE IF NOT EXISTS customers (
  customer_id text PRIMARY KEY, name text NOT NULL, phone text NOT NULL UNIQUE,
  address text NOT NULL,
  language text NOT NULL DEFAULT 'en', do_not_call boolean NOT NULL DEFAULT false, do_not_call_at timestamptz);

CREATE TABLE IF NOT EXISTS technicians (technician_id text PRIMARY KEY, name text NOT NULL);

CREATE TABLE IF NOT EXISTS visits (
  visit_id text PRIMARY KEY, customer_id text NOT NULL REFERENCES customers, service_date date NOT NULL,
  status text NOT NULL DEFAULT 'booked' CHECK (status IN ('booked','confirmed','held','cancelled')),
  reason text, appliance text, problem text, landmark text,
  updated_at timestamptz NOT NULL DEFAULT now(), UNIQUE (visit_id, service_date));

-- One row per technician slot. A row can hold one visit, so a slot cannot be booked twice.
CREATE TABLE IF NOT EXISTS schedule (
  technician_id text NOT NULL REFERENCES technicians, service_date date NOT NULL,
  window_start time NOT NULL CHECK (window_start IN ('09:00','11:00','14:00','16:00')),
  visit_id text UNIQUE, open_reason text,
  FOREIGN KEY (visit_id, service_date) REFERENCES visits (visit_id, service_date),
  PRIMARY KEY (technician_id, service_date, window_start));

CREATE TABLE IF NOT EXISTS waitlist (
  waitlist_id text PRIMARY KEY, customer_id text NOT NULL REFERENCES customers, position int NOT NULL UNIQUE,
  accepted_window time NOT NULL, appliance text, problem text, landmark text,
  status text NOT NULL DEFAULT 'waiting' CHECK (status IN ('waiting','promoted')),
  visit_id text REFERENCES visits, reason text);

CREATE TABLE IF NOT EXISTS call_responses (
  event_id text PRIMARY KEY, visit_id text NOT NULL REFERENCES visits, attempt int NOT NULL,
  kind text NOT NULL CHECK (kind IN ('key','text','no_answer','human_resolution','finalize')), value text,
  outcome jsonb,
  received_at timestamptz NOT NULL DEFAULT now(), processed_at timestamptz);

CREATE TABLE IF NOT EXISTS handoffs (
  handoff_id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, visit_id text NOT NULL REFERENCES visits,
  event_id text NOT NULL REFERENCES call_responses, reason_code text NOT NULL, reason text NOT NULL,
  priority text NOT NULL CHECK (priority IN ('urgent','normal')), blocks_visit boolean NOT NULL,
  status text NOT NULL DEFAULT 'open' CHECK (status IN ('open','resolved')),
  resolution text, resolution_event_id text UNIQUE REFERENCES call_responses(event_id),
  thread_id text, -- NULL for a visit that was never called
  created_at timestamptz NOT NULL DEFAULT now(), resolved_at timestamptz,
  UNIQUE (event_id, reason_code));

CREATE TABLE IF NOT EXISTS outbox (
  doc_id text PRIMARY KEY, collection text NOT NULL, document jsonb NOT NULL, sent_at timestamptz);

-- Seeding writes one row. Thread IDs are run_id:visit_id:attempt.
CREATE TABLE IF NOT EXISTS demo_run (run_id text PRIMARY KEY, service_date date NOT NULL);
```

## 2. Tomorrow's schedule by technician (PostgreSQL)

```sql
SELECT t.name AS technician, to_char(s.window_start,'HH24:MI') AS starts, s.visit_id, c.name AS customer,
       COALESCE(v.status,'open') AS status, v.landmark, COALESCE(v.reason, s.open_reason) AS reason
FROM schedule s JOIN technicians t USING (technician_id)
LEFT JOIN visits v ON v.visit_id = s.visit_id LEFT JOIN customers c ON c.customer_id = v.customer_id
WHERE s.service_date = (now() AT TIME ZONE 'Asia/Kolkata')::date + 1
ORDER BY t.name, s.window_start;
```

| technician | starts | visit_id | customer | status | landmark | reason |
|---|---|---|---|---|---|---|
| Asha | 09:00 | V01 | Demo Customer V01 | confirmed | near the temple | V01 confirmed at 09:00: Fridge, not getting cold, near the temple. |
| Asha | 11:00 | W01 | Demo Customer W01 | confirmed | near the demo water tank | W01 confirmed at 11:00: washing machine, not spinning, near the demo water tank. |
| Asha | 14:00 | W03 | Demo Customer W03 | confirmed | opposite the test school | W03 confirmed at 14:00: geyser, not heating, opposite the test school. |
| Asha | 16:00 | - | - | open | - | freed by V10; nobody waiting accepts 16:00 |
| Bala | 09:00 | V02 | Demo Customer V02 | held | - | V02 pressed a wrong key twice. |
| Bala | 11:00 | V05 | Demo Customer V05 | confirmed | in front of the bank | V05 confirmed at 11:00: washing machine, not draining, in front of the bank. |
| Bala | 14:00 | V08 | Demo Customer V08 | confirmed | bus stand | V08 confirmed at 14:00: AC, water leaking, bus stand. |
| Bala | 16:00 | V07 | Demo Customer V07 | confirmed | in front of the school | V07 moved 14:00 to 16:00: the customer chose an open slot. |
| Dev | 09:00 | V03 | Demo Customer V03 | held | - | V03 did not answer twice. |
| Dev | 11:00 | V06 | Demo Customer V06 | held | - | V06 reported a danger: “There is a burning smell from the microwave”. |
| Dev | 14:00 | V09 | Demo Customer V09 | held | - | V09 asked not to be called again; a person must decide about the visit. |
| Dev | 16:00 | - | - | open | - | never booked; nobody waiting accepts 16:00 |

## 3. One saved call (MongoDB, `calls`)

One document per call. Turns are stored under their event ID, so saving a turn twice changes nothing.

```javascript
db.calls.findOne({visit_id: "V01"})
```

```json
{
  "_id": "demo93ff7be7:V01:1",
  "attempt": 1,
  "turns": {
    "demo93ff7be7:V01:1:1": {
      "kind": "key",
      "agent": "Namaste! Main Shramii call desk ka automated assistant bol raha hoon. Kal subah 9 se 11 baje aapki repair visit hai. Aap Hindi, English ya Tamil mein baat kar sakte hain. Press 1 to confirm tomorrow’s visit, 2 to cancel, 3 to reschedule.",
      "order": 1,
      "reply": "1",
      "language": null,
      "extracted": null,
      "agent_reply": "Bahut badhiya, dhanyavaad. Kaunsi machine mein dikkat hai, aur kya ho raha hai?"
    },
    "demo93ff7be7:V01:1:2": {
      "kind": "text",
      "agent": "Bahut badhiya, dhanyavaad. Kaunsi machine mein dikkat hai, aur kya ho raha hai?",
      "order": 2,
      "reply": "Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11.",
      "language": "hinglish",
      "extracted": {
        "intent": "give_details",
        "urgent": false,
        "opt_out": false,
        "problem": "not getting cold",
        "landmark": "near the temple",
        "language": "hinglish",
        "question": null,
        "appliance": "Fridge",
        "other_day": null,
        "time_phrase": "subah 9 se 11",
        "requested_window": "09:00"
      },
      "agent_reply": "Ho gaya! Aapki visit kal subah 9 se 11 baje ke liye confirm hai. Aur kuch?"
    },
    "demo93ff7be7:V01:1:3": {
      "kind": "no_answer",
      "agent": "Ho gaya! Aapki visit kal subah 9 se 11 baje ke liye confirm hai. Aur kuch?",
      "order": 3,
      "reply": "",
      "language": null,
      "extracted": null,
      "agent_reply": ""
    }
  },
  "visit_id": "V01",
  "language": "hinglish"
}
```

## 4. Cases sent to a person (MongoDB, `decision_logs`)

```javascript
db.decision_logs.find({route: "human"}, {visit_id: 1, reason: 1, priority: 1})
```

| _id | visit_id | priority | reason |
|---|---|---|---|
| demo93ff7be7:V02:1:2 | V02 | normal | V02 pressed a wrong key twice. |
| demo93ff7be7:V03:2:1 | V03 | normal | V03 did not answer twice. |
| demo93ff7be7:V05:1:3 | V05 | normal | V05 asked “How much will the repair cost?”; the FAQ has no answer, so a person will follow up. The visit stays confirmed. |
| demo93ff7be7:V06:1:2 | V06 | urgent | V06 reported a danger: “There is a burning smell from the microwave”. |
| demo93ff7be7:V09:1:1 | V09 | normal | V09 asked not to be called again; a person must decide about the visit. |

A ticket does not always stop a visit. V05 asked a question the FAQ cannot answer, so a person follows up,
but the visit stays confirmed.
