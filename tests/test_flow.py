"""V01 end to end, and MongoDB recovery."""

from conftest import ScriptedModel, reply

from shramii import mongo, runner, store


def current_state():
    with store.connect() as conn:
        return runner.snapshot_visit(store.BookingStore(conn), "V01")


def test_v01_confirms_after_a_restart_and_replays_without_changes(demo_day):
    model = ScriptedModel(reply())

    runner.run_call("V01", script=runner.SCRIPTS["V01"][:1], model=model)
    after_key = current_state()
    assert (after_key["status"], after_key["technician"], after_key["window"], after_key["tickets"]) == \
        ("booked", "Asha", "09:00", 0)
    assert model.calls == 0

    # A second run_call opens new connections and a new graph: the saved thread resumes.
    result = runner.run_call("V01", model=model)
    done = current_state()
    assert (done["status"], done["technician"], done["window"], done["tickets"]) == ("confirmed", "Asha", "09:00", 0)
    assert (done["appliance"], done["problem"], done["landmark"]) == ("fridge", "not cooling", "near the temple")
    assert model.calls == 1
    with mongo.connect() as client:
        db = mongo.database(client)
        assert len(db.calls.find_one({"_id": result["thread_id"]})["turns"]) == 2
        assert db.decision_logs.count_documents({}) == 2

    before = runner.fingerprint()
    again = runner.run_call("V01", model=model)
    assert all(turn["replayed"] for turn in again["turns"])
    assert runner.fingerprint() == before
    assert model.calls == 1


def test_booking_commits_while_mongodb_is_down(demo_day, monkeypatch):
    with monkeypatch.context() as down:
        down.setenv("MONGODB_URI", "mongodb://127.0.0.1:1/")
        runner.run_call("V01", model=ScriptedModel(reply()))
    assert current_state()["status"] == "confirmed"

    with store.connect() as conn, mongo.connect() as client:
        db = mongo.database(client)
        assert db.decision_logs.count_documents({}) == 0
        assert mongo.send_outbox(conn, db) == {"sent": 4, "pending": 0}
        assert db.decision_logs.count_documents({}) == 2
