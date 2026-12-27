# Shramii voice agent

Calls tomorrow's repair customers, collects details and updates the schedule. All data is mock data.
[SPEC.md](SPEC.md) is the source of truth.

**Built so far (Gate 4):** every rule in section 4, the single commit transaction with waiting-list
promotion, human tickets with resume, the failure paths, the FAQ search, the evaluation, the full
day and the dashboard. There is no voice yet.

## Setup (Windows, Python 3.11 or 3.12)

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Fill in `.env`. The app reads only `DATABASE_URL` and `MONGODB_URI` to find its databases, so any
PostgreSQL and MongoDB will do. It keeps everything in a PostgreSQL schema and a MongoDB database
both named `shramii`.

If LangSmith answers `403 Forbidden`, your account is probably in another region: set
`LANGSMITH_ENDPOINT` (see `.env.example`).

## Optional: portable databases

No administrator rights and no changes to installed databases. Unzip these into `.tools\`:

| Download | Result |
|---|---|
| [postgresql-18.6-1-windows-x64-binaries.zip](https://get.enterprisedb.com/postgresql/postgresql-18.6-1-windows-x64-binaries.zip) | `.tools\pgsql\bin\pg_ctl.exe` |
| [mongodb-windows-x86_64-8.3.18.zip](https://fastdl.mongodb.org/windows/mongodb-windows-x86_64-8.3.18.zip) | `.tools\mongodb\bin\mongod.exe` (rename the top folder to `mongodb`) |

Start (leave `DATABASE_URL` and `MONGODB_URI` empty the first time and they are filled in):

```powershell
.\.venv\Scripts\python.exe scripts\local_db.py start
```

Stop:

```powershell
.\.venv\Scripts\python.exe scripts\local_db.py stop
```

PostgreSQL listens on `127.0.0.1:5433` with a generated password. MongoDB listens on
`127.0.0.1:27018` without a password, which is acceptable only for mock data on your own machine.

## Dashboard

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

It opens on `127.0.0.1` only. Four sections: call simulator, schedule before and after, human review,
and evaluation with database evidence. Free text is read by the live model. Pictures are in
[docs/screens](docs/screens).

## Run

The whole mock day, from a clean start to one reason for every visit, slot and waiting customer:

```powershell
.\.venv\Scripts\python.exe -m shramii.cli day
```

The same day with the live model and FAQ search:

```powershell
.\.venv\Scripts\python.exe -m shramii.cli day --live
```

```powershell
.\.venv\Scripts\python.exe -m shramii.cli schedule
```

```powershell
.\.venv\Scripts\python.exe -m shramii.cli check
```

```powershell
.\.venv\Scripts\python.exe -m shramii.cli seed
```

A scripted call with the real model (`V01`, `V02`, `V04`, `V07` or `V08`):

```powershell
.\.venv\Scripts\python.exe -m shramii.cli demo V07
```

Deliver the same events again and confirm that nothing changes:

```powershell
.\.venv\Scripts\python.exe -m shramii.cli replay V07
```

Open tickets and queued retries, then a person's decision (`confirm`, `confirm_safe`, `cancel` or
`close`, as the ticket allows; a ticket nobody resolves stays open):

```powershell
.\.venv\Scripts\python.exe -m shramii.cli tickets
```

```powershell
.\.venv\Scripts\python.exe -m shramii.cli resolve 1 confirm
```

```powershell
.\.venv\Scripts\python.exe -m shramii.cli retry-logs
```

```powershell
.\.venv\Scripts\python.exe -m pytest
```

## Measured results

Each command adds a numbered run and never rewrites an earlier one, so failures stay visible.

| Command | Measures | Results |
|---|---|---|
| `python -m shramii.cli evaluate` | The 8 cases plus V01 and V10: scripted once, live 3 times | [docs/results.md](docs/results.md) |
| `python -m shramii.cli faq-eval` | FAQ gate; `--holdout` uses questions never used for tuning | [docs/faq_results.md](docs/faq_results.md) |
| `python -m shramii.cli extract-eval` | 15 live extraction samples, by field | [docs/extraction_results.md](docs/extraction_results.md) |

The FAQ and extraction questions were committed before the search code, in commit `609a52b`
(27 Dec 2026, 20:27 IST), and have not been edited since. `data/faq_holdout.json` came later and was
never used for tuning.

`evaluate` uses its own `shramii_eval_*` schemas, so the demo data is not touched.

`seed` resets only the `shramii` data. `pytest` uses a scripted model and its own `shramii_test`
schema and database, so it needs no API key and leaves the demo data alone.

## How a turn runs

1. `calling_agent` checks contact permission and reads the menu.
2. `wait_for_reply` pauses with `interrupt()`. It writes nothing.
3. `check_flags` runs the urgent and opt-out rules before any model call.
4. For free text, `detail_agent` asks `sarvam-105b` for a validated `CustomerReply`, giving it the
   agent's last sentence, the booked window and the windows offered.
5. `decision_agent` calls `decide()`, which is plain Python and only proposes. Before a move, cancel
   or release, `words.py` reads the customer's own words. If they do not support what the model
   read, the agent asks one yes/no question and changes nothing.
6. `commit` applies the proposal in one transaction, and builds the reply and the logs from what
   actually happened.
7. A blocking ticket pauses the call in `await_human` until a person resolves it.

A question goes to the FAQ search: entries are embedded once, the top three go to the model, and it
returns one entry ID or `NONE`. The agent reads out the stored text, never the model's words.

Each input has a stable event ID, so delivering it again changes nothing.

## Known gaps

The word checks in `words.py` are deliberately not extended any further. No list covers every
sentence, so the safety net is one yes/no question and then a person.

- A refusal with no "no" in it, such as "4 baje office mein rahunga", passes if the model also misreads it.
- Nonsense at the menu can be read as "confirm". It only leads to a question when details are missing,
  but a promoted visit already has its details, so it could be confirmed.
- "Cancel every visit" cancels that caller's own visit. It can never touch anyone else's.
- When a safety or opt-out rule answers before the model, an English sentence from a customer whose
  saved language is Hindi gets a Hinglish reply.
- Safety phrases lean towards a person: some harmless sentences will be flagged as urgent.
- The model is not fully repeatable, even at temperature 0.
- The backup embedding model has only been tested with stand-ins.
