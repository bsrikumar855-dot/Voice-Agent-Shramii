"""MongoDB transcripts and decision logs, fed from the PostgreSQL outbox."""

from pymongo import MongoClient
from pymongo.errors import PyMongoError

from shramii import config


def connect() -> MongoClient:
    return MongoClient(config.require("MONGODB_URI"), serverSelectionTimeoutMS=3000)


def database(client: MongoClient):
    return client[config.NAMESPACE]


def _upsert(db, collection: str, document: dict) -> None:
    if collection == "calls":
        # One transcript per thread, turns keyed by event ID, so a retry or a late write is harmless.
        fields = {"visit_id": document["visit_id"], "attempt": document["attempt"],
                  f"turns.{document['event_id']}": document["turn"]}
        if document["turn"].get("language"):
            fields["language"] = document["turn"]["language"]
        db.calls.update_one({"_id": document["thread_id"]}, {"$set": fields}, upsert=True)
    else:
        db[collection].replace_one({"_id": document["_id"]}, document, upsert=True)


def send_outbox(conn, db) -> dict:
    """Send pending records. MongoDB being down never affects the booking."""
    pending = conn.execute(
        "SELECT doc_id, collection, document FROM outbox WHERE sent_at IS NULL ORDER BY doc_id"
    ).fetchall()
    sent = 0
    for row in pending:
        try:
            _upsert(db, row["collection"], row["document"])
        except PyMongoError:
            break
        conn.execute("UPDATE outbox SET sent_at = now() WHERE doc_id = %s", (row["doc_id"],))
        sent += 1
    return {"sent": sent, "pending": len(pending) - sent}
