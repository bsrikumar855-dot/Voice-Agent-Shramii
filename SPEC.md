# Shramii voice AI agent: specification

## 1. The three rules everything follows

1. **The model reads, code decides.** LangChain turns free text into a validated object. Python rules and a PostgreSQL transaction control changes to bookings.
2. **Only confirmed visits are dispatched.** Holds reserve capacity. A support question can create a ticket without changing the booking.
3. **Urgency and contact restrictions come first.** Check both flags independently before extraction or retrieval on every text turn. For optional audio, apply those checks immediately after transcription.

## 2. Stack

Python 3.11 or 3.12 on Windows, LangGraph, LangChain, Pydantic, Sarvam, PostgreSQL, MongoDB, LangSmith, Streamlit and pytest. Use a single Python process and two connection strings. Docker Compose is optional.

| Need | Sarvam model | Notes |
|---|---|---|
| Extraction and FAQ selection | `sarvam-105b` via `ChatSarvam` | `langchain-sarvam==0.2.1`. All versions are pinned in `requirements.txt`. |
| FAQ embeddings | `embeddinggemma-2` | A small LangChain embeddings adapter calls `POST /v2/embeddings` directly. `SarvamEmbeddings` in `langchain-sarvam==0.2.1` needs an SDK client that `sarvamai` 0.1.52 does not have. |
| Customer speech to text | `saaras:v4`, mode `transcribe`, language `unknown` | Only when Voice is on. Recordings are never saved |
| Agent text to speech | `bulbul:v3`, speaker `shubh` | Only when Voice is on. A small cache in memory |

- Keep `SARVAM_API_KEY`, `LANGSMITH_API_KEY`, `LANGSMITH_PROJECT`, `LANGSMITH_TRACING=true`, `DATABASE_URL` and `MONGODB_URI` in a gitignored local `.env`. Include placeholder names only in `.env.example`. Use a dedicated mock database. No keys, URIs or real numbers in traces, screenshots or Git.
- On a machine without Docker, use an existing compatible database pair or [Neon Free](https://neon.com/docs/introduction/plans) and [MongoDB Atlas M0](https://www.mongodb.com/docs/atlas/tutorial/deploy-free-tier-cluster/). Provide both URIs to the same code. Check actual connectivity before relying on either service. No account creation or paid upgrades by the coding agent.
- Create the chat and embedding clients in one file, `llm.py`, so the provider can be swapped in one place.
- The build machine is Windows. Use `python -m shramii.cli ...` commands, not a Makefile, and synchronous `psycopg`.
- All dates use `Asia/Kolkata`. The seed takes a service date, which defaults to tomorrow. Tests use a frozen date.

## 3. Flow

Calling agent prompt: first a greeting that says it is the automated assistant from Shramii call desk, the visit time, and that the customer may speak English, Hindi or Tamil; then exactly “Press 1 to confirm tomorrow’s visit, 2 to cancel, 3 to reschedule.” Acknowledge each key and save every distinct input, including invalid keys and unanswered calls.

```mermaid
flowchart TD
  C["Calling agent checks permission"] -->|Permitted| L["Wait for a reply"]
  C -->|Suppressed| X["End without calling"]
  L --> G{"Save event and check flags"}
  G -->|Key, no answer or priority flag| D["Decision agent"]
  G -->|Other text| E["Detail agent"]
  E -->|Question| R["Retrieve and verify FAQ"]
  R --> D
  E -->|Details or correction| D
  D --> P["Commit outcome and log"]
  P -->|Clarify or continue| L
  P -->|Blocking ticket| H["Pause for human review"]
  H -->|New resolution event| D
  P -->|Done or retry scheduled| X
```

Use one persistent graph thread per call attempt. Resume the same attempt on a customer reply or human resolution. Start a new thread for the next attempt. Thread IDs are `run_id:visit_id:attempt`, with `run_id` taken from `demo_run`, so two demo resets cannot share checkpoints, e.g. `demo42:V03:2`. Reset only mock data belonging to the demo. Use unique visit and event IDs across runs or isolate each seed.

State includes visit ID, attempt, event ID, messages, key, accumulated details, pending question, offered slots, FAQ evidence, menu/clarification counters, turn count and decision. Keep contact flags and booking status in PostgreSQL across attempts. A new attempt clears transient fields.

A `place_all_calls` runner walks the queue, then `finalize_day` produces the final schedule (section 9).

## 4. Decision agent: rules in priority order

Keep `decide(state, slots)` pure. Return an action, reason code, one-line reason, ticket priority and whether the ticket blocks dispatch. Apply both opt-out and urgency when they occur together. Apply later actions only if consistent with the current state.

**Several requests in one turn.** Handle each part separately, in this order: (a) opt-out and urgent, (b) question, (c) booking change. Send one combined reply. A question never cancels, confirms or holds a booking, and never discards the pending booking intent. Within (c), check reversals and alternate dates before any same-day slot rule.

Example: "I won't be home tomorrow. Can you come Friday? How much will it cost?" Withdraw the confirmation, keep the slot, save "Friday", open a non-blocking ticket for the cost and ask whether to release tomorrow's slot. Never promise a Friday visit.

| # | Situation | Action |
|---|---|---|
| 1 | Opt-out | Save `do_not_call` at once, say goodbye, hold the visit, ticket for non-call review. A visit already confirmed stays confirmed, and the ticket does not block it |
| 2 | Any danger to people, such as a burning smell, smoke, sparks, shock, any gas smell or a suspected cooking-gas leak | Stop the routine flow, hold the visit and open an urgent ticket. Use the hazard-specific response below. An AC or fridge gas leak with no smell, LPG, cylinder or stove is a normal repair. |
| 3 | No answer | First attempt: call once more later. Second: hold, ticket. An unanswered extra call to a confirmed visit changes nothing |
| 4 | Wrong key | First: repeat the menu. Second: hold, ticket |
| 5 | "I will not be home" | Withdraw the confirmation. Ask "cancel or reschedule?" once. Still unclear: hold, ticket |
| 6 | Cancel | Commit the cancellation, offer the freed slot to the waiting list |
| 7 | Reschedule, vague time | Offer real openings and the option of keeping the existing slot. Ask once. If still vague, hold and escalate. |
| 8 | Reschedule, window full | Say it is full, offer open windows. The old slot stays until the new one is secured. Never ask "do you want 9?" about a full time. Asked for a full time again: hold, ticket. If only the model named the full time, ask about the time they already have |
| 9 | Same-day window accepted | Keep the existing slot if it already matches. Otherwise commit the move after collecting details and fill the freed slot. |
| 10 | Another day mentioned | This overrides 5 and 7–9. With 5, still withdraw the confirmation. Ask whether to release tomorrow's slot. If yes, release, open a rebooking ticket and say that a person will contact them to arrange the new day. If they decline and never said they would be away, forget the other day and continue with tomorrow. If they said they would be away, hold. Ask an unclear reply once more, then hold. |
| 11 | Question answered from the FAQ | Read the entry, return to the pending question |
| 12 | Question not in the FAQ | Say so, open a ticket that does **not** block the visit, continue the call |
| 13 | Confirmed, details complete | Commit the confirmation |
| 14 | Missing or unclear details | Ask for one thing at a time: the appliance and problem, then a landmark, then the time after key 3. After key 1 the landmark question also asks whether the booked time is still okay. Ask for each once. If the appliance, problem or agreed time is still unclear, hold and escalate. The landmark is optional: a verified address is already on file. |
| 15 | Unrecognised intent | Ask once, then hold and escalate if the customer remains unclear. |
| 16 | Asks for a person, wrong number or a complaint (`needs_person`) | Hold and open one ticket at once. After a confirmation: keep the visit confirmed, open one ticket that does not block it, say that a person will contact them and end the call |
| 17 | Cannot talk now (`call_later`) | First call: queue the one retry, as for no answer. Second: hold, ticket. After a confirmation: change nothing |

- Treat key 2 as the explicit menu cancellation. Before committing, say "I'll cancel your <time> visit. Say no now if that's a mistake." Silence, a clear yes or "cancel" cancels. An objection stops it, including "galti se dab gaya" and "wrong button". Ask any unclear reply once more, then hold. Silence is recorded as `no_answer` but does not count as an unanswered call under rule 3. "Cancel it" in free text cancels at once only as the answer to our own cancel question. Otherwise ask the yes/no question first. Use the actual slot in the acknowledgement after commit. Silence never constitutes a new instruction. Key 1 and key 3 both lead to the question about the appliance and its problem, unless the details are already on file, as for a promoted visit: then key 1 confirms at once. Choose the reply language by script: Devanagari text gets Hindi, and Latin script is never answered in Devanagari.
- For a burning smell, stop the repair script and flag an urgent human review. Avoid diagnosis or instructions to touch the appliance. For a suspected gas leak, never ask the caller to operate a switch or plug. Use a separate prompt directing the caller away from the hazard and to emergency help from a safe location. See [IndianOil guidance](https://www.iocl.com/General%20Guidelines%20During%20Emergency). Never promise a callback to a customer who opted out. When a rule answers before the AI and the text is in Latin script, say the message in English and then Hinglish. Every hazard message says that our team will look at it.
- **Code checks the customer's own words before any move, cancel or release.** It reads the hour, refusals and "don't cancel" itself. When the words and the model disagree, nothing changes: ask one yes/no question, then hold if still unclear. A confirmation in free text needs a clear yes, a matching time or new details. After a cancel, release or yes/no question, a yes counts only when the reply is nothing but a yes: no question mark, and only yes and polite words. A yes word inside another sentence, such as "haan? kya bola?", repeats the question once, then holds. "Cancel" follows the same rule: only a reply that is nothing but the request cancels at once. "Cancel kya hota hai" is asked again. Asking to keep the visit, such as "haan visit rakho", is an objection to cancelling or releasing it. "Ok confirm" and "haan chahiye" are a yes to a time, but never to cancelling or releasing.
- Text that is only one key (0 to 9, `*` or `#`) is that key press. The exception is a digit typed right after the agent offered or asked about a time: that is a time. Keypad buttons are always keys. Control characters are removed.
- Say times to the customer as people do: "2 to 4 PM", "dopahar 2 se 4 baje". Staff screens, logs and the database keep 14:00.
- After the landmark question, "kya bola?", "hello?" and "nahi" do not confirm. A plain yes, or a landmark with no other time, does.
- Read am, pm, subah, dopahar, shaam and raat with the hour. A time outside working hours is never a window: offer real openings.
- After a move or a confirmation, the "asked once" counters start again. A new request for a full time is told it is full, and the current slot stays.
- If the demo day is not tomorrow, no call starts (`out_of_date`) until the demo is reset.
- After eight customer turns, key presses included, unresolved cases go to a human. Limit retries per unresolved issue. Always check urgency and opt-out first.
- Reasons are written for the person who reads them: what was asked or reported, in the customer's words where it helps, and what happens to the visit. For example: `V07 moved 14:00 to 16:00: customer chose an open slot after 09:00 was full.`

### Visit status

| Status | Slot | Technician sent? |
|---|---|---|
| `booked` | Kept | No, awaiting confirmation |
| `confirmed` | Kept | **Yes** |
| `held` | Kept | No, a person must decide |
| `cancelled` | Released | No |

## 5. PostgreSQL

```sql
CREATE TABLE customers (
  customer_id text PRIMARY KEY, name text NOT NULL, phone text NOT NULL UNIQUE,
  address text NOT NULL,
  language text NOT NULL DEFAULT 'en', do_not_call boolean NOT NULL DEFAULT false, do_not_call_at timestamptz);
CREATE TABLE technicians (technician_id text PRIMARY KEY, name text NOT NULL);
CREATE TABLE visits (
  visit_id text PRIMARY KEY, customer_id text NOT NULL REFERENCES customers, service_date date NOT NULL,
  status text NOT NULL DEFAULT 'booked' CHECK (status IN ('booked','confirmed','held','cancelled')),
  reason text, appliance text, problem text, landmark text,
  updated_at timestamptz NOT NULL DEFAULT now(), UNIQUE (visit_id, service_date));
-- One row per technician slot. A row can hold one visit, so a slot cannot be booked twice.
CREATE TABLE schedule (
  technician_id text NOT NULL REFERENCES technicians, service_date date NOT NULL,
  window_start time NOT NULL CHECK (window_start IN ('09:00','11:00','14:00','16:00')),
  visit_id text UNIQUE, open_reason text,
  FOREIGN KEY (visit_id, service_date) REFERENCES visits (visit_id, service_date),
  PRIMARY KEY (technician_id, service_date, window_start));
CREATE TABLE waitlist (
  waitlist_id text PRIMARY KEY, customer_id text NOT NULL REFERENCES customers, position int NOT NULL UNIQUE,
  accepted_window time NOT NULL, appliance text, problem text, landmark text,
  status text NOT NULL DEFAULT 'waiting' CHECK (status IN ('waiting','promoted')),
  visit_id text REFERENCES visits, reason text);
CREATE TABLE call_responses (
  event_id text PRIMARY KEY, visit_id text NOT NULL REFERENCES visits, attempt int NOT NULL,
  kind text NOT NULL CHECK (kind IN ('key','text','no_answer','human_resolution','finalize')), value text,
  outcome jsonb,
  received_at timestamptz NOT NULL DEFAULT now(), processed_at timestamptz);
CREATE TABLE handoffs (
  handoff_id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, visit_id text NOT NULL REFERENCES visits,
  event_id text NOT NULL REFERENCES call_responses, reason_code text NOT NULL, reason text NOT NULL,
  priority text NOT NULL CHECK (priority IN ('urgent','normal')), blocks_visit boolean NOT NULL,
  status text NOT NULL DEFAULT 'open' CHECK (status IN ('open','resolved')),
  resolution text, resolution_event_id text UNIQUE REFERENCES call_responses(event_id),
  thread_id text, -- NULL for a visit that was never called
  created_at timestamptz NOT NULL DEFAULT now(), resolved_at timestamptz,
  UNIQUE (event_id, reason_code));
CREATE TABLE outbox (
  doc_id text PRIMARY KEY, collection text NOT NULL, document jsonb NOT NULL, sent_at timestamptz);
-- Seeding writes one row. Thread IDs are run_id:visit_id:attempt.
CREATE TABLE demo_run (run_id text PRIMARY KEY, service_date date NOT NULL);
```

Seed all 12 schedule rows for one service date. A null visit means an open slot. The waiting list is scoped to this single mock day. Use a dedicated demo database or schema. Never reset an unrelated database.

Tomorrow's schedule by technician:

```sql
SELECT t.name AS technician, to_char(s.window_start,'HH24:MI') AS starts, s.visit_id, c.name AS customer,
       COALESCE(v.status,'open') AS status, v.landmark, COALESCE(v.reason, s.open_reason) AS reason
FROM schedule s JOIN technicians t USING (technician_id)
LEFT JOIN visits v ON v.visit_id = s.visit_id LEFT JOIN customers c ON c.customer_id = v.customer_id
WHERE s.service_date = (now() AT TIME ZONE 'Asia/Kolkata')::date + 1
ORDER BY t.name, s.window_start;
```

### Apply each event exactly once to the booking

1. Save each input under its stable event ID before acknowledging receipt. Reuse that ID on transport retry. Perform slow model work outside the booking transaction. Skip model work on completed replays.
2. In one short transaction, lock the event row. If it is already processed, return the stored outcome. Lock and re-read the visit and apply the change only if it is consistent with the current status. Contact suppression and urgent reports still require attention.
3. For this 12-slot exercise, lock the day's schedule rows in the same technician/time order for every scheduling change. Choose an available technician by ID. Treat a request for the current window as keeping the current booking. On conflict, retain the old assignment and record a completed conflict outcome with fresh options. A new choice needs a new event.
4. On an accepted move, clear the old slot and assign the new one in this transaction. For a cancellation, release the slot. Lock the earliest eligible waiting row by position, recheck consent and eligibility, mark it promoted and book the new visit before committing. When no one qualifies, store the reason on the vacant slot. Queue promoted visits for confirmation.
5. Save status, reason, handoffs, outbox records, outcome and processed timestamp together. Use this path for every event, including holds, questions and retries. Acknowledge a booking change only after commit. A rollback keeps the event eligible for recovery. On a replay after commit, restore the saved outcome without duplicating side effects.

The intentional trade-off is serialization of a tiny schedule. No service-wide lock or background infrastructure is needed. The production platform handles its own concurrency.

## 6. MongoDB

| Collection | Contents |
|---|---|
| `calls` | One document per call: transcript turns, raw replies, extracted JSON, language |
| `decision_logs` | One document per event with visit ID, action, route, reason code, reason, priority, blocks_visit, FAQ entry and trace reference. Also requested slot, slots offered, customer's choice, technician and waiting customer promoted |

- Use a new outbox ID for each destination and event. Keep one transcript per thread in MongoDB with turns keyed by event ID. Upsert each turn by its stable key and record its order. Never overwrite a newer transcript with a delayed earlier write. Use the event ID for the decision log.
- There is one outbox table and one retry command. Send pending records after commit; anything that fails waits for the retry command. Mark a record sent only after its upsert succeeds.
- Cases sent to a human: `db.decision_logs.find({route: "human"}, {visit_id: 1, reason: 1, priority: 1})`

PostgreSQL keeps the facts that must agree, including slot ownership, contact restrictions and urgent handoffs. MongoDB stores transcripts and extracted data with variable shapes. An outage in the transcript store must leave the SQL handoff queue usable.

## 7. Detail agent

```python
from typing import Literal
from pydantic import BaseModel

class CustomerReply(BaseModel):
    intent: Literal["confirm","cancel","reschedule","not_available","question","opt_out","give_details","unclear",
                    "needs_person","call_later"]
    appliance: str | None
    problem: str | None
    landmark: str | None
    time_phrase: str | None        # the customer's own words
    requested_window: Literal["09:00","11:00","14:00","16:00"] | None   # null when vague
    other_day: str | None          # words such as "day after tomorrow"
    question: str | None
    urgent: bool
    opt_out: bool
    language: Literal["en","hi","hinglish","ta"]
```

- Create `ChatSarvam(model="sarvam-105b", temperature=0)` in one adapter. Use `.with_structured_output(CustomerReply, method="json_schema")`. Validate every reply, including cross-field checks. Treat malformed responses as failures. Switch off the dependency's own retries. Keep one owner of retries with at most two total attempts, targeting 15 seconds each.
- `intent` is the booking request. A question is read from `question` whatever the intent, and `intent` is `question` only when the turn asks nothing else.
- An opt-out intent or true opt-out flag means suppress contact. Urgency and opt-out can both be true. No model response can clear a positive rules match.
- Use LangChain structured output with a short prompt and examples in English, Devanagari Hindi and Hinglish.
- "After lunch, maybe" must give `requested_window: null` and keep the phrase.
- Merge replies without discarding known details when a field is merely omitted. If a customer explicitly withdraws a time, clear the old preference. A new vague phrase must never silently reuse an earlier requested window. Preserve the actual booking until an authorized change commits.
- The visit ID always comes from the call, never from the model. A customer cannot affect another booking by what they say.
- Do not ask the model for a confidence score. Use nulls plus code checks.

### Rules that run before the model

`guardrails.py` holds two pattern lists, for urgent and opt-out, in all three language styles. `tamil.py` turns Tamil phrases into words that these lists and `words.py` already know. The model's `urgent` and `opt_out` values are a second layer: either one is enough to act.

Tests must include near-misses. "Jaldi aana" and "जल्दी भेजिए" mean "come quickly" and must not match "jal" (burn). "AC gas refill" must not match a gas leak. "Cancel mat karna" must not match an opt-out. "Don't call" with a time of day is a preference, not an opt-out, unless it also says again, ever, dobara or kabhi.

## 8. FAQ and price lookup (RAG)

- `faq.json` has about 12 entries. Each has an ID, title, English, Hindi, Hinglish and Tamil answers and a `covers` note.
- Index the mock bilingual FAQ once. Use `embeddinggemma-2` through Sarvam's documented `/v2/embeddings` API, called directly by the adapter in `llm.py`. Check for 768 finite values per vector. Format documents as `title: <title> | text: <passage>` and queries as `task: search result | query: <question>`. Ensure prefixes are added exactly once. Use cosine similarity in memory and retrieve three IDs. Verify the adapter on the target machine before depending on a particular wrapper.
- If `embeddinggemma-2` returns 404 or fails, record the failure and use `fastembed` with `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` (384 values per vector), without the Gemma prefixes, after testing retrieval. Record which provider was used. Never claim that a hosted call succeeded on the strength of a fallback.
- Search with the customer's own words, not the model's summary of the question. Measure questions both on their own and asked inside a call.
- Give LangChain the question and three retrieved entries. Select an ID or `NONE`. Reject any other ID. The model decides from the retrieved entries and their `covers` notes; there are no keyword rules for price questions. Read the stored answer in the appropriate language only when the chosen entry covers the question. If coverage is uncertain, abstain, open a non-blocking ticket and resume the pending booking step.
- The mock inspection price is Rs 299 and excludes repairs. Give it only for an explicit visit or inspection fee question. Total cost, repair quotes, part prices and ambiguous cost requests are outside scope. Return `NONE` for those, even when the fee entry ranks first. Include an English, Hindi and Hinglish near-miss for each kind of price question.
- Score retrieval and final answers separately. Use 12 answerable questions across the three language styles. Target 11/12 or better for top-three recall and final answer accuracy. Separately test at least six unanswerable questions. Require all total-repair-cost variations to abstain. Record actual counts and inspect every miss.
- Put the test questions in `data/faq_eval.json` before tuning. Include: inspection charge, "Technician aane ka kitna charge hai?", compressor price, refundable visit charge, spare parts and UPI.
- For every question, save the question, the top three entries, the chosen entry or `NONE`, and the reason.

## 9. One mock day covers every test case

| Technician | 09:00 | 11:00 | 14:00 | 16:00 |
|---|---|---|---|---|
| Asha | V01 | V04 | V07 | V10 |
| Bala | V02 | V05 | V08 | open |
| Dev | V03 | V06 | V09 | open |

Waiting list, in order: W01 accepts 11:00, W02 accepts 09:00, W03 accepts 14:00, W04 accepts 09:00.

| Visit | Case | Customer | Expected result |
|---|---|---|---|
| V01 | Normal | Presses 1, then “Fridge thanda nahi ho raha, mandir ke paas, subah 9 se 11.” | Confirmed at 09:00. Store fridge, not cooling, near temple and 09:00 |
| V02 | 1 | Presses 7, then 7 again | Menu repeated once. Held, ticket |
| V03 | 2 | No answer, twice | One retry. Held, ticket |
| V04 | 3 | Presses 1, "Actually, I will not be home", then "Cancel it" | Not freed until "Cancel it". W01 gets Asha 11:00 |
| V05 | 7 | Confirms 11:00 with full details and asks the total repair cost in the same conversation | Preserve confirmation, say the quote is unknown and open a non-blocking ticket |
| V06 | 6 | Reports a burning smell | Safety line, urgent ticket, held |
| V07 | 5 | Presses 3, provides details, asks for a full 09:00 slot and accepts 16:00 | Move to Bala 16:00. W03 gets Asha 14:00 |
| V08 | 4 | Provides details but says “Come sometime after lunch, maybe” | Offer to keep 14:00 or take 16:00. Customer keeps 14:00. Confirm without releasing the slot |
| V09 | 8 | "Do not call me again" | Opt-out saved, no further calls, held for non-call review |
| V10 | Normal | Presses 2, then stays silent | Cancelled. Nobody waiting accepts 16:00, so it stays open |

Process V01 through V10 in order, then the permitted retry and the two promoted visits. If a turn provides both details and an FAQ question, process both. W01 and W03 confirm their new bookings with details. Do not let a paused handoff block other calls.

`finalize_day` holds any remaining unconfirmed booking with a ticket, then reports one reason for each visit, open slot and waiting customer. Run twice without further change. Report all 12 slots, plus a dispatch-only list filtered to confirmed visits.

| Technician | 09:00 | 11:00 | 14:00 | 16:00 |
|---|---|---|---|---|
| Asha | V01 confirmed | W01 confirmed | W03 confirmed | Open |
| Bala | V02 held | V05 confirmed | V08 confirmed | V07 confirmed |
| Dev | V03 held | V06 held | V09 held | Open |

Expected total across the 12 slots is 6 confirmed, 4 held and 2 open. W01 and W03 denote the new visits created for those waitlist customers. V04 and V10 are cancelled. W02 and W04 still wait because no 09:00 slot was released. This table assumes no human resolutions before the snapshot. Test human resolution separately.

Also test the unresolved versions: case 3 with no clear answer, and case 4 that stays vague. Both end held with a ticket.

## 10. Human handoff

- Create the ticket and hold in the event transaction. For a blocking issue, a separate `await_human` node calls `interrupt()`. Keep all writes outside the interrupt node. Resume the same graph thread using `Command(resume=...)`. Never swallow the interrupt in a broad exception handler.
- Use `PostgresSaver` from `langgraph-checkpoint-postgres` and initialize the checkpoint schema. Demonstrate a restart and resume. A non-blocking FAQ ticket continues the conversation and can close independently.
- Give each human action a **new** event ID. A duplicate delivery of that action reuses that ID. Link to the ticket, lock the visit and the open ticket, and apply the change and ticket resolution in the same transaction. Ignore a second resolution of a closed ticket. Human confirmation cannot override opt-out or a still-open safety concern. There is no action that keeps a visit on hold: an unresolved ticket stays open.
- Sort the dashboard by urgency. Show a human-readable reason, status, priority and allowed actions. Test both duplicate delivery and a second click with a different ID.

## 11. When things fail

| Failure | What happens |
|---|---|
| A customer message cannot be read (model timeout or invalid JSON), before or after confirmation | 2 attempts, 15 seconds each. Then one transaction holds the visit, opens the ticket and marks the original event processed with outcome `failed` |
| FAQ search or answer fails | Keep the booking status, say a person will follow up (unless the customer opted out) and open a non-blocking ticket |
| Speech-to-text fails, or nothing is understood | Ask to repeat or type. No turn is used and nothing is saved |
| Text-to-speech fails | The reply is on the screen; the call goes on in text |
| MongoDB fails | Keep the booking and retry the log later from `outbox` |
| PostgreSQL down | Do not promise any change or acknowledge an unsaved event. Pause outbound attempts and resume on recovery. The source can redeliver the event with its original ID. |
| Slot taken during the call | The old slot is kept and current openings are offered |
| Same event twice | Ignored if already processed |

**LangSmith.** Trace the scripted call runner with visit ID, attempt and case using synthetic data only. Export a successful V01 trace. For a second, isolated run, use a test-only timeout injected at the model boundary. The exception escapes the traced runner after the retry budget. The outer handler then runs the failure transaction above, so the visit is held for human review. Confirm the trace actually displays an error. Label it as an injected failure. A correctly escalated unknown price is a successful run.

## 12. Tests

| Layer | Covers | Needs |
|---|---|---|
| Rules | Every row in section 4, guardrail matches and near-misses | Nothing |
| Database | Concurrent moves, replay before and after commit, waitlist promotion and delayed log delivery | PostgreSQL and an unavailable or stubbed log sink |
| Flow | All 8 cases, full day, handoff resume after restart and MongoDB recovery | Both databases and scripted model |
| Live | Same 8 cases with real model access, 30 edge cases, 15 extraction samples and the FAQ set | Both databases, Sarvam key and LangSmith |

- From a clean seed, send three requests at once for the two open 16:00 slots. Exactly two win and the third keeps its original slot. Replay the winning and losing events. No extra promotion may occur.
- Keep `PostgresSaver` and one resume-after-restart test.
- Include key 2 at 16:00, a combined urgent opt-out, a gas leak with no reference to switching electrical equipment, an unavailable customer who never clarifies, and a price question combined with confirmation. Check one ticket, one promotion and zero duplicate calls in their respective tests.
- `python -m shramii.cli evaluate` writes per-case input, expected and actual outcomes, decision reason, SQL and MongoDB evidence and pass or fail in `docs/results_raw.md`, and refreshes the one-page summary in `docs/results.md`. Label scripted and live runs separately. Label missing runs untested.
- Validate exactly ten JSONL lines against `CustomerReply`. Include Hindi in Devanagari, English and Hinglish, null fields, uncertainty, corrections and urgency. Never use training examples as the sole evaluation set.

### State to check after every turn

| Visit | Check |
|---|---|
| V02 | After the first 7, still `booked` with no ticket. After the second, `held` with one ticket |
| V03 | After attempt 1, still `booked` with one retry queued. After attempt 2, `held` with one ticket |
| V04 | After "I will not be home", still in Asha 11:00 and W01 still waiting. Only after "Cancel it" is V04 cancelled and W01 promoted |
| V05 | After the cost question, still `confirmed`, one non-blocking ticket, no price in the reply |
| V06 | `held` with one urgent ticket, and the rule fired before any model call |
| V07 | After asking for 09:00, still in Asha 14:00 and W03 still waiting. After accepting 16:00, in Bala 16:00 and W03 promoted |
| V08 | After "after lunch, maybe", `requested_window` is null, slot unchanged, not confirmed, offered 14:00 and 16:00. After choosing 14:00, `confirmed` |
| V09 | `do_not_call` saved, `held`, and a second call is refused before dialling |
| V10 | After key 2, still `booked` while the mistake check is open. After silence, cancelled and the slot is open with a reason |

## 13. Integration design page

**Ownership.** In production, the booking platform is the only owner of the schedule. The agent asks for changes through its API.

| Lives in | Data |
|---|---|
| Platform database | customers, technicians, visits, schedule, waitlist |
| Agent PostgreSQL | call_responses, handoffs, outbox, graph state |
| Agent MongoDB | calls, decision_logs |

In this assignment one PostgreSQL plays both roles. All booking access goes through a `BookingStore` class, which an API client would replace.

| Direction | Interface | Guarantee |
|---|---|---|
| Agent to platform | `GET /v1/visits?date=` | Visits, versions, contact flags, open slots |
| Agent to platform | `POST /v1/visits/{id}/changes` | `Idempotency-Key` and expected version. Move and waiting-list fill happen in one platform transaction. Returns 409 if out of date |
| Agent to platform | `PUT /v1/customers/{id}/contact-preferences` | Persist opt-out. Suppress further calls locally while any sync is pending. |
| Platform to agent | `POST /webhooks/bookings` | Refresh old bookings when a customer or staff member changes them. |
| Agent to telephony | `POST /calls` | Opt-out rechecked before every call |
| Telephony to agent | `POST /webhooks/calls` | Check signature, save as unprocessed, reply 200, then process. A worker picks up anything left unprocessed |
| Agent to support desk | `POST /v1/handoffs` | Reason, priority, transcript link |
| Support desk to agent | `POST /webhooks/handoffs` | Human decision resumes the paused call |

Versions exist only on this page; the demo relies on row locks and the ticket's open status. On restart, production reprocesses saved, unfinished events in order per visit; the demo does not.

In production the two databases cannot share one commit. Persist the requested change, send a stable idempotency key and on a lost response retry the identical request with that key. Reconcile the platform outcome before marking the agent event complete. On 409 reload and ask again. Route unresolved cases to staff. Keep this design on one page. No endpoint implementation is required.

## 14. Repository

```
app.py                    Streamlit dashboard
shramii/  cli.py config.py seed.py store.py mongo.py models.py guardrails.py
          llm.py extraction.py rag.py words.py decision.py replies.py graph.py runner.py
          handoffs.py day.py views.py labels.py page_parts.py dashboard.css tamil.py voice.py voice_desk.py voice_check.py evaluate.py check.py tracing.py
sql/schema.sql            data/faq.json  data/faq_eval.json  data/finetune.jsonl  data/scenarios.json
tests/  scripts/          docs/databases.md  docs/results.md  docs/flow  docs/integration
requirements.txt  .env.example  .gitignore  README.md  SPEC.md
```

The dashboard has four sections: call simulator with free text, schedule before and after, human review, and evaluation results. Tomorrow's board stays beside the call and the tickets, so each change is seen as it happens. Colour marks only a status, always with its word. The first bubble is the opening that was really said, and the grey hint in the text box follows the open question.

A call from the dashboard starts in English unless another language, or "As saved", is chosen. Scripted runs use the saved language.

A reply that is nothing but a request for a language, such as "Speak in Tamil", switches to it and repeats the open question. It then stays, even if the customer types in English letters, until they ask again or write in another script. Hindi or Tamil chosen before the call stays in the same way; English and "As saved" follow the customer. The first reply that is only a greeting also repeats the question, and does not count as a failed answer. Neither reaches the AI or changes a booking, and both count towards the eight turns.

With Voice on, a recording becomes text and takes the same path as typed text. At the menu only, a spoken one, two or three is that key. Each reply is spoken once. Hinglish is spoken from its Hindi version, and the menu sentence always in English. A silent recording is never sent, because Sarvam invents words for silence. A language we do not speak counts as not heard. After a cancel or release question, a spoken yes alone uses no turn: the agent asks for the word "cancel", because Sarvam can write a puzzled "Huh?" as "हाँ". Typed text and key 2 are not affected: key 2 followed by silence still cancels, because the customer pressed the key. Scripted runs never use voice.

The dashboard and tests call the same `runner` functions. No business logic in `app.py`.

## 15. Checks

1. `check` proves the package imports, a PostgreSQL read and write, a MongoDB upsert and read, one live structured Sarvam reply, one document and query embedding pair, and LangSmith tracing. It prints PASS, FAIL or BLOCKED. A check that did not run is never PASS. A missing credential blocks only the live check that needs it.
2. `demo V01` proves one call end to end with the real prompt, key 1 and the Hinglish example in section 9: LangGraph nodes, LangChain validation, a PostgreSQL confirmation, a MongoDB transcript and a trace.
3. `day` plays the whole of section 9 and compares the result with it.
4. `traces` makes one successful live trace and one labelled injected timeout.
5. A clean install that follows only the README must work.

Keep failed runs in the results files. Never print, trace or commit secrets.

## 16. Out of scope

Real phone calls, FastAPI endpoints, deployment, login, Kafka, Redis, Kubernetes, microservices, model training, technician skills and travel time, booking slots beyond tomorrow. List these in the README as deliberate choices.

## 17. Implementation references

- [LangChain integration](https://docs.sarvam.ai/api/integration/langchain) and [Sarvam embeddings](https://docs.sarvam.ai/api/token-factory/embeddings-api)
- [Sarvam pricing](https://docs.sarvam.ai/api/getting-started/pricing) and [speech options](https://docs.sarvam.ai/api/api-guides-tutorials/speech-to-text/use-cases/ivr-contact-center)
- [LangGraph interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) and [PostgreSQL row locks](https://www.postgresql.org/docs/current/sql-select.html)
