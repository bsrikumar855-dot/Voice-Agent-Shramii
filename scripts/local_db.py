"""Start or stop the optional portable PostgreSQL and MongoDB in .tools/.

The app never uses this file: it only reads DATABASE_URL and MONGODB_URI.
Both servers listen on 127.0.0.1 only.

    python scripts/local_db.py start
    python scripts/local_db.py stop
"""

import secrets
import subprocess
import sys
import time
from pathlib import Path
from urllib.parse import urlsplit

import psycopg
from pymongo import MongoClient
from pymongo.errors import PyMongoError

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / ".tools"
ENV_FILE = ROOT / ".env"
PG_BIN = TOOLS / "pgsql" / "bin"
MONGOD = TOOLS / "mongodb" / "bin" / "mongod.exe"
PG_DATA = TOOLS / "data" / "postgres"
MONGO_DATA = TOOLS / "data" / "mongo"
LOGS = TOOLS / "logs"
PG_PORT, MONGO_PORT = 5433, 27018
MONGO_LOCAL = f"mongodb://127.0.0.1:{MONGO_PORT}/"


def env_value(name: str) -> str:
    if ENV_FILE.exists():
        for line in ENV_FILE.read_text(encoding="utf-8-sig").splitlines():
            key, separator, value = line.partition("=")
            if separator and key.strip() == name:
                return value.strip().strip('"').strip("'")
    return ""


def fill_env(name: str, value: str) -> None:
    """Fill one empty setting in .env. Every other line stays byte for byte."""
    if env_value(name):
        return
    data = ENV_FILE.read_bytes() if ENV_FILE.exists() else b""
    newline = b"\r\n" if b"\r\n" in data else b"\n"
    lines = data.splitlines(keepends=True)
    entry = f"{name}={value}".encode()
    for index, line in enumerate(lines):
        if line.split(b"=")[0].strip().lstrip(b"\xef\xbb\xbf") == name.encode():
            lines[index] = entry + line[len(line.rstrip(b"\r\n")):]
            break
    else:
        if lines and not lines[-1].endswith((b"\n", b"\r")):
            lines[-1] += newline
        lines.append(entry + newline)
    ENV_FILE.write_bytes(b"".join(lines))
    print(f"wrote {name} to .env")


def pg_ctl(*args: str) -> int:
    return subprocess.run([str(PG_BIN / "pg_ctl.exe"), *args, "-D", str(PG_DATA)],
                          stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode


def start_postgres() -> None:
    if not (PG_DATA / "PG_VERSION").exists():
        if env_value("DATABASE_URL"):
            raise SystemExit("DATABASE_URL is already set, so no new local cluster was created.")
        password = secrets.token_urlsafe(24)
        password_file = LOGS / "pw.tmp"
        password_file.write_text(password, encoding="utf-8")
        try:
            subprocess.run([str(PG_BIN / "initdb.exe"), "-D", str(PG_DATA), "-U", "postgres", "-E", "UTF8",
                            "--locale=C", "--auth=scram-sha-256", f"--pwfile={password_file}"],
                           check=True, stdout=subprocess.DEVNULL)
        finally:
            password_file.unlink()
        fill_env("DATABASE_URL", f"postgresql://postgres:{password}@127.0.0.1:{PG_PORT}/shramii")

    if pg_ctl("status") != 0:
        if pg_ctl("start", "-w", "-l", str(LOGS / "postgres.log"), "-o", f"-p {PG_PORT} -h 127.0.0.1") != 0:
            raise SystemExit(f"PostgreSQL did not start. See {LOGS / 'postgres.log'}")

    url = env_value("DATABASE_URL")
    if urlsplit(url).port == PG_PORT:
        with psycopg.connect(url, dbname="postgres", autocommit=True, connect_timeout=10) as conn:
            if not conn.execute("SELECT 1 FROM pg_database WHERE datname = 'shramii'").fetchone():
                conn.execute("CREATE DATABASE shramii")
    print(f"PostgreSQL is running on 127.0.0.1:{PG_PORT}")


def mongo_ping() -> bool:
    try:
        with MongoClient(MONGO_LOCAL, serverSelectionTimeoutMS=1000) as client:
            client.admin.command("ping")
        return True
    except PyMongoError:
        return False


def start_mongo() -> None:
    if not mongo_ping():
        flags = subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP
        subprocess.Popen([str(MONGOD), "--bind_ip", "127.0.0.1", "--port", str(MONGO_PORT),
                          "--dbpath", str(MONGO_DATA), "--logpath", str(LOGS / "mongod.log"), "--logappend"],
                         stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                         creationflags=flags, close_fds=True)
        for _ in range(60):
            if mongo_ping():
                break
            time.sleep(1)
        else:
            raise SystemExit(f"MongoDB did not start. See {LOGS / 'mongod.log'}")
    fill_env("MONGODB_URI", MONGO_LOCAL + "shramii")
    print(f"MongoDB is running on 127.0.0.1:{MONGO_PORT}")


def stop() -> None:
    if (PG_DATA / "PG_VERSION").exists() and pg_ctl("status") == 0:
        pg_ctl("stop", "-w", "-m", "fast")
        print("PostgreSQL stopped")
    if mongo_ping():
        with MongoClient(MONGO_LOCAL, serverSelectionTimeoutMS=2000, directConnection=True) as client:
            options = client.admin.command("getCmdLineOpts")["parsed"]
            if Path(options.get("storage", {}).get("dbPath", "")) != MONGO_DATA:
                print(f"The MongoDB on port {MONGO_PORT} is not this project's; left running")
                return
            try:
                client.admin.command("shutdown")
            except PyMongoError:
                pass  # the server closes the connection as it exits
        print("MongoDB stopped")


if __name__ == "__main__":
    if sys.argv[1:] == ["stop"]:
        stop()
    elif sys.argv[1:] == ["start"]:
        for directory in (LOGS, MONGO_DATA, PG_DATA.parent):
            directory.mkdir(parents=True, exist_ok=True)
        start_postgres()
        start_mongo()
    else:
        raise SystemExit("usage: python scripts/local_db.py start|stop")
