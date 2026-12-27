"""Connectivity checks. PASS, FAIL or BLOCKED; a check that did not run is never PASS."""

import importlib
import os

from shramii import config

MODULES = ["langgraph.graph", "langgraph.checkpoint.postgres", "langchain_sarvam", "psycopg",
           "pymongo", "fastembed", "langsmith", "shramii.runner"]
SAMPLE = "AC thanda nahi kar raha, bus stand ke paas, dopahar 2 se 4."


def check_imports() -> tuple[str, str]:
    for name in MODULES:
        importlib.import_module(name)
    return "PASS", f"{len(MODULES)} modules imported"


def check_postgres() -> tuple[str, str]:
    import psycopg

    with psycopg.connect(config.require("DATABASE_URL"), autocommit=True, connect_timeout=5) as conn:
        # Rolled back afterwards, so the check leaves nothing behind.
        with conn.transaction(force_rollback=True):
            conn.execute(f'CREATE SCHEMA IF NOT EXISTS "{config.NAMESPACE}"')
            conn.execute(f'CREATE TABLE "{config.NAMESPACE}".check_probe (value text)')
            conn.execute(f'INSERT INTO "{config.NAMESPACE}".check_probe VALUES (%s)', ("ठीक है",))
            value = conn.execute(f'SELECT value FROM "{config.NAMESPACE}".check_probe').fetchone()[0]
        version = conn.info.server_version // 10000
    if value != "ठीक है":
        return "FAIL", "read did not match write"
    return "PASS", f"PostgreSQL {version}: wrote and read back Hindi text in schema {config.NAMESPACE}"


def check_mongo() -> tuple[str, str]:
    from shramii import mongo

    with mongo.connect() as client:
        probe = mongo.database(client).check_probe
        probe.update_one({"_id": "probe"}, {"$set": {"value": "ठीक है"}}, upsert=True)
        found = probe.find_one({"_id": "probe"})
        probe.delete_one({"_id": "probe"})
        version = client.server_info()["version"]
    if not found or found["value"] != "ठीक है":
        return "FAIL", "read did not match write"
    return "PASS", f"MongoDB {version}: upserted and read back"


def check_chat() -> tuple[str, str]:
    config.require("SARVAM_API_KEY")
    from shramii import extraction, llm

    result = llm.chat_model(include_raw=True).invoke(extraction.PROMPT.invoke({"text": SAMPLE}).to_messages())
    raw = result["raw"].content
    if result["parsed"] is None:
        return "FAIL", f"reply did not validate: {config.redact(result['parsing_error'])[:300]} | raw: {raw[:300]}"
    return "PASS", f"{llm.CHAT_MODEL} on {SAMPLE!r}\n        raw JSON: {raw.strip()}"


def check_embeddings() -> tuple[str, str]:
    config.require("SARVAM_API_KEY")
    from shramii import llm

    result = llm.embed_with_fallback(["The inspection visit costs Rs 299."], "How much is the inspection fee?")
    size = len(result["query"])
    score = sum(a * b for a, b in zip(result["documents"][0], result["query"]))
    detail = f"provider {result['provider']}, vector size {size}, document/query dot product {score:.3f}"
    if result["primary_failure"]:
        return "FAIL", f"embeddinggemma-2 failed ({result['primary_failure']}); fallback worked: {detail}"
    return "PASS", detail


def check_langsmith() -> tuple[str, str]:
    config.require("LANGSMITH_API_KEY")
    import langsmith as ls

    from shramii.tracing import read_trace

    if not ls.utils.tracing_is_enabled():
        return "FAIL", "LANGSMITH_TRACING is not true"
    with ls.trace(name="shramii_check", inputs={"probe": "synthetic"}) as run:
        run.end(outputs={"ok": True})
    info = read_trace(str(run.id))
    project = os.environ.get("LANGSMITH_PROJECT", "default")
    return "PASS", f"trace {info['name']} status {info['status']} read back from project {project}"


CHECKS = [
    ("imports", check_imports),
    ("PostgreSQL write and read", check_postgres),
    ("MongoDB upsert and read", check_mongo),
    ("Sarvam structured reply", check_chat),
    ("Sarvam document/query embedding", check_embeddings),
    ("LangSmith trace", check_langsmith),
]


def run_checks() -> int:
    failed = 0
    for name, check in CHECKS:
        try:
            status, detail = check()
        except config.MissingSetting as error:
            status, detail = "BLOCKED", str(error)
        except Exception as error:
            status, detail = "FAIL", f"{type(error).__name__}: {config.redact(error)[:400]}"
        failed += status != "PASS"
        print(f"{status:7} {name}: {detail}")
    return 1 if failed else 0
