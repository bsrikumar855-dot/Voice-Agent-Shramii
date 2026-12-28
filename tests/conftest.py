"""Tests use a scripted model and their own schema, so they need no API key."""

import os

# Set before .env is loaded: existing variables are not overwritten.
os.environ["SARVAM_API_KEY"] = ""
os.environ["LANGSMITH_API_KEY"] = ""
os.environ["LANGSMITH_TRACING"] = "false"

from datetime import date

import pytest

from shramii import config, mongo, store
from shramii.models import CustomerReply

SERVICE_DATE = date(2030, 1, 15)  # frozen


def reply(**values) -> CustomerReply:
    fields = dict(intent="give_details", appliance="fridge", problem="not cooling", landmark="near the temple",
                  time_phrase="subah 9 se 11", requested_window="09:00", other_day=None, question=None,
                  urgent=False, opt_out=False, language="hinglish")
    return CustomerReply(**{**fields, **values})


class ScriptedModel:
    def __init__(self, *replies):
        self.replies = list(replies)
        self.calls = 0
        self.prompts = []

    def invoke(self, messages):
        self.calls += 1
        self.prompts.append("\n".join(str(message.content) for message in messages))
        item = self.replies.pop(0)
        if isinstance(item, Exception):
            raise item
        return item


class NoAnswer:
    """Answers NONE to everything."""

    def lookup(self, question, language):
        return {"answer": None, "evidence": {"question": question, "top": [], "choice": "NONE", "reason": "stub"}}


@pytest.fixture(autouse=True)
def no_real_faq(monkeypatch):
    from shramii import rag

    monkeypatch.setattr(rag, "shared", lambda: NoAnswer())


@pytest.fixture
def demo_day(monkeypatch):
    """A clean mock day in a test-only schema and database."""
    # A second name lets two test processes run side by side.
    monkeypatch.setattr(config, "NAMESPACE", os.environ.get("SHRAMII_TEST_NAMESPACE", "shramii_test"))
    try:
        with store.connect():
            pass
        with mongo.connect() as client:
            client.admin.command("ping")
    except Exception as error:
        pytest.skip(f"BLOCKED: databases are not reachable ({type(error).__name__})")
    from shramii import seed

    monkeypatch.setattr(seed, "tomorrow", lambda: SERVICE_DATE)  # the frozen day is always tomorrow
    return seed.seed(SERVICE_DATE)
