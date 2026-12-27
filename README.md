# Shramii voice agent

Calls tomorrow's repair customers, collects details and updates the schedule. All data is mock data.
[SPEC.md](SPEC.md) is the source of truth.

**Built so far (Gate 2):** every rule in section 4, the single commit transaction with waiting-list
promotion, human tickets with resume, and the failure paths. The FAQ lookup is a stub that always
answers "not found". There is no full-day runner, dashboard or voice yet.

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

## Run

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

Open tickets and queued retries, then a person's decision (`confirm`, `confirm_safe`, `cancel`,
`keep_held` or `close`, as the ticket allows):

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

`seed` resets only the `shramii` data. `pytest` uses a scripted model and its own `shramii_test`
schema and database, so it needs no API key and leaves the demo data alone.

## How a turn runs

1. `calling_agent` checks contact permission and reads the menu.
2. `wait_for_reply` pauses with `interrupt()`. It writes nothing.
3. `check_flags` runs the urgent and opt-out rules before any model call.
4. For free text, `detail_agent` asks `sarvam-105b` for a validated `CustomerReply`, giving it the
   agent's last sentence, the booked window and the windows offered.
5. `decision_agent` calls `decide()`, which is plain Python and only proposes.
6. `commit` applies the proposal in one transaction, and builds the reply and the logs from what
   actually happened.
7. A blocking ticket pauses the call in `await_human` until a person resolves it.

Each input has a stable event ID, so delivering it again changes nothing.
