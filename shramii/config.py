"""Settings. Secrets come from .env and are never printed."""

import os
import sys
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env", encoding="utf-8")
if not os.environ.get("LANGSMITH_API_KEY", "").strip():
    os.environ["LANGSMITH_TRACING"] = "false"  # without a key every upload would only print an error

# PostgreSQL schema and MongoDB database. Tests switch both to their own names.
NAMESPACE = "shramii"

SECRET_NAMES = ("SARVAM_API_KEY", "LANGSMITH_API_KEY", "DATABASE_URL", "MONGODB_URI")


class MissingSetting(RuntimeError):
    pass


def require(name: str) -> str:
    value = os.environ.get(name, "").strip()
    if not value:
        raise MissingSetting(f"{name} is not set in .env")
    return value


def redact(text: object) -> str:
    """Remove any configured secret from text before it is shown."""
    out = str(text)
    for name in SECRET_NAMES:
        value = os.environ.get(name, "").strip()
        if value:
            out = out.replace(value, f"<{name}>")
    return out


def setup_console() -> None:
    """Windows consoles default to a code page that cannot print Hindi."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
