"""Command line: check, seed, demo, replay, retry-logs."""

import argparse
import json
import sys
from datetime import date

from shramii import config


def _state(snapshot: dict) -> str:
    slot = f"{snapshot['technician']} {snapshot['window']}" if snapshot["technician"] else "no slot"
    return f"status={snapshot['status']}, slot={slot}, tickets={snapshot['tickets']}"


def _expect(label: str, ok: bool) -> bool:
    print(f"  {'PASS' if ok else 'FAIL'}  {label}")
    return ok


def _v01_expectations(number: int, after: dict) -> bool:
    place = after["technician"] == "Asha" and after["window"] == "09:00" and after["tickets"] == 0
    if number == 1:
        return _expect("after key 1: still booked, Asha 09:00, no ticket", after["status"] == "booked" and place)
    ok = _expect("after details: confirmed, Asha 09:00, no ticket", after["status"] == "confirmed" and place)
    appliance, problem, landmark = (str(after[k] or "").lower() for k in ("appliance", "problem", "landmark"))
    return _expect("stored fridge, not cooling, near the temple",
                   ("fridge" in appliance or "refrigerator" in appliance)
                   and "cool" in problem and "temple" in landmark) and ok


def demo(visit_id: str) -> int:
    from shramii import mongo, runner, store
    from shramii.tracing import read_trace

    result = runner.run_call(visit_id)
    print(f"Thread {result['thread_id']}")
    ok = True
    for number, turn in enumerate(result["turns"], 1):
        print(f"\nTurn {number}: {turn['kind']} {turn['value']!r}  [event {turn['event_id']}]")
        outcome = turn["outcome"]
        if turn["replayed"]:
            print(f"  already processed, stored outcome: {outcome['action']} - {outcome['reason']}")
            continue
        if turn["extracted"]:
            print("  extracted: " + json.dumps(turn["extracted"], ensure_ascii=False))
        print(f"  decision: {outcome['action']} - {outcome['reason']}")
        print(f"  agent says: {turn['agent_reply']}")
        print(f"  state: {_state(turn['after'])}")
        ok = _v01_expectations(number, turn["after"]) and ok

    with store.connect() as conn:
        row = conn.execute(
            """SELECT v.visit_id, v.status, t.name AS technician, to_char(s.window_start, 'HH24:MI') AS starts,
                      v.appliance, v.problem, v.landmark, v.reason
               FROM visits v JOIN schedule s USING (visit_id, service_date)
               JOIN technicians t USING (technician_id) WHERE v.visit_id = %s""",
            (visit_id,),
        ).fetchone()
    print("\nPostgreSQL row:\n" + json.dumps(row, ensure_ascii=False, indent=2))
    with mongo.connect() as client:
        transcript = mongo.database(client).calls.find_one({"_id": result["thread_id"]})
    print("\nMongoDB transcript (calls):\n" + json.dumps(transcript, ensure_ascii=False, indent=2, default=str))
    ok = _expect("transcript read back with both turns", bool(transcript) and len(transcript["turns"]) == 2) and ok

    if result["trace_id"]:
        try:
            info = read_trace(result["trace_id"])
            print(f"\nLangSmith trace: {info['name']}, status {info['status']}, "
                  f"{info['runs']} runs, {info['root_runs']} root\n  {info['url']}")
        except RuntimeError as error:
            print(f"\nLangSmith trace: BLOCKED - {error}")
    else:
        print("\nLangSmith trace: BLOCKED - tracing is off")
    return 0 if ok else 1


def replay(visit_id: str) -> int:
    from shramii import runner

    before = runner.fingerprint()
    processed = [r for r in before["postgres.call_responses"] if r["visit_id"] == visit_id and r["processed_at"]]
    if len(processed) < len(runner.SCRIPTS[visit_id]):
        print(f"Nothing to replay. Run: python -m shramii.cli demo {visit_id}")
        return 1
    result = runner.run_call(visit_id)
    after = runner.fingerprint()
    for turn in result["turns"]:
        print(f"re-delivered {turn['event_id']}: already processed = {turn['replayed']}")
    for name in before:
        print(f"  {'unchanged' if before[name] == after[name] else 'CHANGED  '}  {name} ({len(after[name])} rows)")
    same = before == after and all(turn["replayed"] for turn in result["turns"])
    print("PASS  nothing changed" if same else "FAIL  replay changed something")
    return 0 if same else 1


def retry_logs() -> int:
    from shramii import mongo, store

    with store.connect() as conn, mongo.connect() as client:
        counts = mongo.send_outbox(conn, mongo.database(client))
    print(f"sent {counts['sent']}, still pending {counts['pending']}")
    return 1 if counts["pending"] else 0


def main(argv: list[str] | None = None) -> int:
    config.setup_console()
    parser = argparse.ArgumentParser(prog="python -m shramii.cli")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("check", help="PASS, FAIL or BLOCKED for each dependency")
    seed_cmd = commands.add_parser("seed", help="reset the mock day")
    seed_cmd.add_argument("--date", type=date.fromisoformat, help="service date, default tomorrow (IST)")
    for name in ("demo", "replay"):
        command = commands.add_parser(name)
        command.add_argument("visit_id", choices=["V01"])
    commands.add_parser("retry-logs", help="send pending MongoDB records")
    args = parser.parse_args(argv)

    try:
        if args.command == "check":
            from shramii.check import run_checks

            return run_checks()
        if args.command == "seed":
            from shramii.seed import seed

            info = seed(args.date)
            print(f"Seeded run {info['run_id']} for {info['service_date']}: 10 visits, 12 slots, "
                  "3 technicians, 4 waiting customers")
            if not info["mongo_reset"]:
                print("MongoDB was not reachable: old transcripts were not cleared")
            return 0
        if args.command == "demo":
            return demo(args.visit_id)
        if args.command == "replay":
            return replay(args.visit_id)
        return retry_logs()
    except Exception as error:
        print(f"ERROR {type(error).__name__}: {config.redact(error)}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
