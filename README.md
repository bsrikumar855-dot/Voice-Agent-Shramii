# Shramii call desk

## What it does

A home-repair company has ten visits booked for tomorrow. This agent calls each customer, understands
the answer in English, Hindi, Hinglish or Tamil, and updates the schedule. It confirms, cancels or moves the
visit, gives a freed slot to the next waiting customer, and passes anything unclear or unsafe to a
person. The calls can be typed or spoken, and every customer is made up.

![The call simulator: V07 asks for a full time and accepts 16:00](docs/screens/1-call-simulator.png)

More pictures: [schedule](docs/screens/2-schedule.png), [human review](docs/screens/3-human-review.png),
[evaluation](docs/screens/4-evaluation.png).

### What the assignment asked for, and where it is

| Asked for | Where |
|---|---|
| Calling agent | `calling_agent` in [graph.py](shramii/graph.py), with its sentences in [replies.py](shramii/replies.py) |
| Detail agent | `detail_agent` in [graph.py](shramii/graph.py), with its AI instructions in [extraction.py](shramii/extraction.py) |
| Decision agent | [decision.py](shramii/decision.py) |
| Integration design | [One page](docs/integration/integration-design.pdf) |
| LangGraph | [graph.py](shramii/graph.py) |
| LangChain | [extraction.py](shramii/extraction.py), [llm.py](shramii/llm.py) and [rag.py](shramii/rag.py) |
| RAG (search before answering) | [rag.py](shramii/rag.py), over the entries in [faq.json](data/faq.json) |
| LangSmith traces, one good and one failed | [A good call, V07](https://aws.smith.langchain.com/public/d798c230-08b6-44d0-8b7d-0d7405f080a8/r/01a2bfd2-7825-7670-bc2b-1eae0aa6fb2f?start_time=2026-12-29T03%3A22%3A51.301445Z) and [a failed one, V01 with an injected timeout](https://aws.smith.langchain.com/public/ce633421-fdce-4904-bd44-292a61911f52/r/01a2bfd2-8a4b-7708-be78-27b3969f130b?start_time=2026-12-29T03%3A22%3A55.947328Z) |
| PostgreSQL schema and schedule query | [databases.md](docs/databases.md), sections 1 and 2; the schema is also in [schema.sql](sql/schema.sql) |
| MongoDB document and query | [databases.md](docs/databases.md), sections 3 and 4 |
| No double booking | [How it is prevented](#how-double-booking-is-prevented), in [store.py](shramii/store.py) and tested in [test_cases.py](tests/test_cases.py) |
| Results for the 8 cases | [results.md](docs/results.md) |
| 10 JSONL samples for fine-tuning | [finetune.jsonl](data/finetune.jsonl). They are examples only; no model was trained |
| Flow diagram | [Picture](docs/flow/flow-diagram.png) and [PDF](docs/flow/flow-diagram.pdf) |
| Demo video | https://youtu.be/UcsZoEV8j6A |

## Quick start

You need Windows and Python 3.11 or 3.12. Run everything in PowerShell from the project folder.

**No API keys?** You can still do steps 1, 3 and 4. These work without any key: `seed`, `day`, `schedule`,
all the tests, and the dashboard's **Run full day (scripted)** button, schedule, human review, evaluation
and key presses. In `check`, the three online checks show `BLOCKED`, which is expected. Only typing free text,
`day --live` and the live measurements need a [Sarvam](https://www.sarvam.ai) key.
[LangSmith](https://smith.langchain.com) only records traces; without its key, tracing is off.

**1. Install**

```powershell
py -3.11 -m venv .venv
```

The next step downloads 89 packages and can take five minutes.

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

```powershell
Copy-Item .env.example .env
```

**2. Fill in `.env`**

Add the API keys you have, and a LangSmith project name. If your LangSmith account is outside the default
US region, set `LANGSMITH_ENDPOINT` too; a `403 Forbidden` from the check below usually means this.

**3. Databases**

*If you already have PostgreSQL and MongoDB*, put their addresses in `DATABASE_URL` and `MONGODB_URI`.
Everything stays inside a schema and a database named `shramii`.

*If not*, use portable copies. They need no administrator rights. Leave the two addresses empty and
make a folder named `.tools` in the project folder:

```powershell
New-Item -ItemType Directory -Force .tools
```

Download these two files and unzip both into `.tools`:

| Download | You should then have |
|---|---|
| [PostgreSQL 18.6](https://get.enterprisedb.com/postgresql/postgresql-18.6-1-windows-x64-binaries.zip) (328 MB) | `.tools\pgsql\bin\pg_ctl.exe` |
| [MongoDB 8.3.18](https://fastdl.mongodb.org/windows/mongodb-windows-x86_64-8.3.18.zip) (882 MB) | `.tools\mongodb\bin\mongod.exe`, after renaming the folder `mongodb-win32-x86_64-windows-8.3.18` to `mongodb` |

```powershell
.\.venv\Scripts\python.exe scripts\local_db.py start
```

This starts both on your own machine only and fills in the two addresses. To stop them later, use
`stop` in place of `start`.

**4. Check, load and run**

```powershell
.\.venv\Scripts\python.exe -m shramii.cli check
```

```powershell
.\.venv\Scripts\python.exe -m shramii.cli seed
```

```powershell
.\.venv\Scripts\python.exe -m shramii.cli day
```

`day` plays all the calls with scripted customers and a scripted AI, and ends with `PASS`. Add `--live`
to use the real AI.

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Open <http://127.0.0.1:8501> if your browser does not open by itself. Pick a visit, press **Start call**, and type what a
customer might say.

## How a call sounds

| | |
|---|---|
| Agent | Hello! This is the automated assistant from Shramii call desk, about your repair visit tomorrow, 9 to 11 AM. You can talk to me in English, Hindi or Tamil. Press 1 to confirm tomorrow’s visit, 2 to cancel, 3 to reschedule. |
| Customer | presses 1 |
| Agent | Great, thank you. Which appliance is giving you trouble, and what is wrong with it? |
| Customer | My fridge is not cooling |
| Agent | Got it. Is there a landmark near your home? And is tomorrow, 9 to 11 AM, still okay for you? |
| Customer | Near the Ganesh temple, yes that time is fine |
| Agent | Done! Your visit is confirmed for tomorrow, 9 to 11 AM. Anything else? |

A call from the dashboard starts in English, unless you choose Hindi, Tamil or "As saved" beside **Start call**. It then follows
the customer into Hindi, Hinglish or Tamil. A chosen Hindi or Tamil stays, even when
the customer answers in English. "Speak in Tamil" does the same during a call, and "Speak in English" changes it back. There is no language key, because 1 must mean "confirm".

### Speaking instead of typing

![A Tamil call by voice](docs/screens/5-voice.png)

1. Open the dashboard at <http://127.0.0.1:8501>. The browser gives the microphone only to this address, not to a network one.
2. Choose the customer's language, turn on **Voice** and press **Start call**. The agent greets you aloud.
3. Press the microphone, speak, and press stop. Allow the microphone when the browser asks.

The words you said appear in the conversation and take the same path as typed text, so the voice never decides a booking.
Typing and the key buttons work as before. Voice needs a Sarvam key; without one, or if it fails, the call goes on in text.
Recordings are sent to Sarvam to be written down, and are never saved here. To cancel by voice, say the word "cancel": a yes
alone is not enough.

## The eight cases

| # | Customer says | System does | Why |
|---|---|---|---|
| 1 | Presses 7, twice | Repeats the menu once, then puts the visit on hold for a person | A wrong key is not an answer |
| 2 | Does not pick up, twice | Calls once more, then holds | Silence never cancels a booking |
| 3 | Presses 1, then "I will not be home", then "Cancel it" | Asks "cancel or reschedule?", keeps the slot, and cancels only on the clear answer | People change their mind mid-call |
| 4 | "Come sometime after lunch, maybe" | Offers the real times, 2 to 4 PM or 4 to 6 PM, and waits for a clear one | A guess could send someone at the wrong time |
| 5 | Asks for 09:00, which is full | Says so, offers 16:00, and moves the visit only after a yes | The old slot stays safe until the new one is certain |
| 6 | "There is a burning smell" | Gives a safety message, opens an urgent ticket and holds the visit | Fixed rules catch common dangers before the AI is asked; the AI looks for any other |
| 7 | "How much will the repair cost?" | Says it does not know, opens a ticket, and keeps the visit confirmed | Only the Rs 299 visit fee is known; it never invents a price |
| 8 | "Do not call me again" | Saves the opt-out, holds the visit, and refuses the next call before dialling. A visit they had already confirmed stays confirmed | Their choice applies to every later call |

Other everyday situations are handled too: asking for a person, a wrong number, "call me later", a time at
night, or a visit no longer needed. See [docs/edge_cases.md](docs/edge_cases.md).

Measured results are in [docs/results.md](docs/results.md).

## Price list

| What | Price |
|---|---|
| Visit and inspection | Rs 299 |
| Cancelling before the technician arrives | Free |
| Repairs and parts | Not listed. The agent says it does not know, and a person follows up |

These are the only prices the agent knows. They are stored in [data/faq.json](data/faq.json).

## How it works

![How one call works, from the menu to the saved result](docs/flow/flow-diagram.png)

1. **Calling agent** checks the customer may be called, greets them, reads the menu and waits.
2. **Fixed rules** look for danger and "don't call me" before any AI is used.
3. **Detail agent** asks Sarvam's `sarvam-105b` to turn free text into a checked form.
4. Questions go to a small **FAQ search**. The AI may only pick a stored answer, or none.
5. **Decision agent** is ordinary Python. It compares the AI's reading with the customer's own words.
6. If the two disagree, it asks one yes/no question, then passes the call to a person.
7. One database transaction saves the result, and the reply is written from what was saved.
8. LangGraph remembers each call, so it can pause for a person and continue, even after a restart.

To see how this would plug into a real booking platform, open the one-page
[integration design](docs/integration/integration-design.png) ([PDF](docs/integration/integration-design.pdf)).

## Which database holds what

**PostgreSQL** holds facts that must agree with each other: customers, visits, the schedule, the
waiting list, opt-outs, tickets and every customer event. Moving a visit touches several of these at
once, so they must all change or none.

**MongoDB** holds what was said and why: transcripts, the AI's reading and the decision log. Each call
has a different shape, and nothing here decides a booking. If MongoDB is down, bookings still work and
the logs are sent later with `python -m shramii.cli retry-logs`.

The table schema, both queries and a real saved document are in [docs/databases.md](docs/databases.md).

## How double booking is prevented

- Each technician and time is **one row** that can hold one visit, so a slot cannot be booked twice.
- Every change **locks the day's rows in the same order** first, so two calls cannot take one slot.
- Moving a visit and giving away its old slot happen in **one transaction**.
- Every key press or sentence has **its own ID**, so sending it twice counts once.

A test sends three requests for the last two slots at the same moment, 20 times. Two always win, and
the third customer keeps their original slot.

## Tests and evaluation

The tests use a scripted AI and their own database area. They need no API key and take about four minutes:

```powershell
.\.venv\Scripts\python.exe -m pytest
```

These use the live AI. Each adds a numbered run and never rewrites an earlier one. Run one at a time, or
Sarvam may refuse some requests. Put `.\.venv\Scripts\python.exe -m` in front:

| Command | Measures | Results |
|---|---|---|
| `shramii.cli evaluate` | The 8 cases and two normal calls: once scripted, three times live | [summary](docs/results.md), [every run](docs/results_raw.md) |
| `shramii.cli faq-eval` | 24 FAQ questions. `--in-call` asks them the way a caller would; `--holdout` uses 12 more that were never used for tuning | [faq_results.md](docs/faq_results.md) |
| `shramii.cli extract-eval` | 15 sentences, scored field by field | [extraction_results.md](docs/extraction_results.md) |

`shramii.cli edge-eval <label>` runs the 30 extra situations in [docs/edge_cases.md](docs/edge_cases.md), and
`shramii.cli voice-check` speaks 25 lines in three languages and checks what was heard ([voice_results.md](docs/voice_results.md)).

The FAQ questions and the 15 sentences were committed before the search code, in commit `609a52b`, and
have not been edited since.

For the other commands, run `.\.venv\Scripts\python.exe -m shramii.cli --help`.

## Known gaps

- **Unusual refusals.** "4 baje office mein rahunga" has no "no" in it. If the AI also misreads it, the
  visit could move. No word list covers every sentence, so we stopped adding words; asking once and
  then handing over is the safety net.
- **Invented details.** If the AI invents appliance details the customer never gave, a visit could be
  confirmed without a clear yes.
- **A question that names a time.** "4 baje kyun?" ("why 4?") can be taken as choosing an offered 16:00, if the
  AI also reads it that way.
- **A landmark counts as a yes to the time.** After key 1 the agent asks for a landmark and whether the time is still
  okay. "Near the temple" alone confirms, because the customer already pressed 1.
- **Questions that do not sound like one.** "Can my neighbour's child open the door for you?" was read as
  "I will not be home", so the FAQ was never searched.
- **Two questions at once.** The FAQ search gives one answer or none, so "What is the fee, and do you take
  UPI?" goes to a person even though both answers are stored.
- **A spoken "Huh?" can be written as "हाँ".** Sarvam did it about 4 times in 10. So by voice a yes alone never cancels:
  the agent asks for the word "cancel" (0 of 20 puzzled sounds cancelled a visit). When "Huh?" is heard correctly, the
  visit can go on hold for a person (4 of the 20). After key 2, silence or a yes still cancels, because the customer pressed the key.
- **Short Tamil answers by voice.** "வேண்டாம்" (no) was understood 5 times in 10. A miss is never taken as a yes, so the
  agent asks again.
- **Voice is slow.** You wait about 6 to 12 seconds for each reply.
- **Voice is a demo, not a phone line.** You take turns, it cannot be interrupted, and noise or a strong accent will cause
  mistakes. We measured it with clean computer voices, not real people.
- **Languages.** English, Hindi, Hinglish and Tamil. Tamil is read only in Tamil script, not in English letters.
- **Extra questions.** The agent sometimes asks "yes or no?" when a person would have understood.
- **Safety rules are cautious.** Some harmless sentences will be marked urgent.
- **Asking for a language must be the whole reply.** "Speak in Tamil" works; "My fridge is broken, speak in Tamil" is read as
  the fridge problem only, because a sentence that merely mentions a language must not change it.
- **"What did you say?" sometimes opens a ticket.** The AI can read it as a real question. The visit is not affected.
- **The AI is not fully repeatable.** The same sentence can be read differently on another day.
- **The backup FAQ model** has only been tested with stand-ins, because Sarvam's never failed.
- **The demo is for one day.** After midnight the agent refuses to call until you reset the demo day.
- **After a crash,** a half-finished turn completes only when the same event is sent again.

## Left out on purpose

Real phone calls, live streaming voice, web endpoints, login, deployment, message queues, training a model,
technician skills and travel time, and booking any day other than tomorrow.

## AI tools

AI coding tools were used to build this project, as the brief allows. [SPEC.md](SPEC.md) is the
specification the code was written against.
