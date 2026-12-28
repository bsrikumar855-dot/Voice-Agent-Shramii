"""FAQ search with a fake embedder and a scripted chooser: no network."""

import json

import pytest
from conftest import ScriptedModel, reply
from test_cases import Call, said, state, tickets

from shramii import config, extraction, mongo, rag
from shramii.models import CustomerReply

ENTRIES = rag.load_entries()


class WordEmbedder:
    """Bag of words, enough to rank entries in a test."""

    builds = 0

    def _vector(self, text):
        found = [0.01] * 64
        for word in text.lower().split():
            found[sum(map(ord, word.strip("?.,"))) % 64] += 1.0
        return found

    def embed_documents(self, texts, titles=None):
        type(self).builds += 1
        return [self._vector(t) for t in texts]

    def embed_query(self, text):
        return self._vector(text)


class Broken:
    def embed_documents(self, texts, titles=None):
        raise ConnectionError("provider is down")


def choose(entry_id, included=True):
    return rag.FaqChoice(reason="scripted", note_includes_question=included, entry_id=entry_id)


def faq(*choices, primary=WordEmbedder, fallback=WordEmbedder):
    return rag.Faq(chooser=ScriptedModel(*choices), primary=primary, fallback=fallback)


def top_id(question):
    return faq().search(question)[1][0][0]["id"]


def test_the_agent_reads_the_stored_text_in_the_right_language():
    first = top_id("inspection visit fee")
    entry = next(e for e in ENTRIES if e["id"] == first)
    for language in ("en", "hi", "hinglish"):
        result = faq(choose(first)).lookup("inspection visit fee", language)
        assert result["answer"] == entry[language]


def test_an_id_outside_the_three_is_rejected():
    three = [e["id"] for e, _ in faq().search("inspection visit fee")[1]]
    other = next(e["id"] for e in ENTRIES if e["id"] not in three)
    for bad in (other, "made_up"):
        result = faq(choose(bad)).lookup("inspection visit fee", "en")
        assert result["answer"] is None
        assert result["evidence"]["choice"] == "NONE" and "rejected" in result["evidence"]["reason"]


def test_the_models_own_no_wins_over_its_id():
    """Seen live: "the note excludes repair cost", followed by that entry's ID."""
    result = faq(choose(top_id("inspection visit fee"), included=False)).lookup("inspection visit fee", "en")
    assert (result["answer"], result["evidence"]["choice"]) == (None, "NONE")


def test_entries_are_embedded_once():
    WordEmbedder.builds = 0
    search = faq(choose("NONE"), choose("NONE"))
    search.lookup("one question", "en")
    search.lookup("another question", "en")
    assert WordEmbedder.builds == 1


def test_a_failed_provider_falls_back_and_is_recorded():
    evidence = faq(choose("NONE"), primary=Broken).lookup("inspection fee", "en")["evidence"]
    assert "MiniLM" in evidence["provider"] and "ConnectionError" in evidence["primary_failure"]


def test_evidence_reaches_the_decision_log(demo_day, monkeypatch):
    first = top_id("visit fee")
    search = faq(choose(first))
    monkeypatch.setattr(rag, "shared", lambda: search)
    call = Call("V05", said("question", question="visit fee", language="en"))
    call.send("1")
    turn = call.send("What is the visit fee?")
    with mongo.connect() as client:
        log = mongo.database(client).decision_logs.find_one({"_id": turn["event_id"]})
    assert log["faq_entry"] == first and log["faq"]["reason"] == "scripted"
    assert len(log["faq"]["top"]) == 3 and all("score" in t for t in log["faq"]["top"])
    assert tickets("V05") == [] and next(e for e in ENTRIES if e["id"] == first)["en"] in turn["agent_reply"]


def test_faq_failure_keeps_the_booking_and_opens_a_non_blocking_ticket(demo_day, monkeypatch):
    broken = faq(primary=Broken, fallback=Broken)
    monkeypatch.setattr(rag, "shared", lambda: broken)
    call = Call("V05", reply(time_phrase="11 baje", requested_window="11:00"), said("question", question="fee?"))
    call.send("1")
    call.send("Fridge thanda nahi, mandir ke paas, 11 baje")
    call.send("What is the fee?")
    assert state("V05")["status"] == "confirmed"
    assert [(t["reason_code"], t["blocks_visit"]) for t in tickets("V05")] == [("faq_failed", False)]


def _data(name):
    return (config.ROOT / "data" / name).read_text(encoding="utf-8")


def test_no_test_sentence_is_in_a_prompt():
    prompts = extraction.SYSTEM + rag.SYSTEM
    sentences = [s["text"] for s in json.loads(_data("extraction_samples.json"))["samples"]]
    evaluation = json.loads(_data("faq_eval.json"))
    sentences += [q["question"] for q in evaluation["answerable"] + evaluation["unanswerable"]]
    everything = json.loads(_data("scenarios.json"))["scenarios"] + json.loads(_data("edge_cases_live.json"))["scenarios"]
    for scenario in everything:
        sentences += [t["value"] for t in scenario["turns"] if t["kind"] == "text"]
    assert [s for s in sentences if len(s) > 1 and s in prompts] == []  # "2" alone is not a sentence


def test_finetune_lines():
    lines = [json.loads(line) for line in _data("finetune.jsonl").splitlines() if line.strip()]
    assert len(lines) == 10
    outputs = [CustomerReply.model_validate(line["output"]) for line in lines]
    assert {o.language for o in outputs} == {"en", "hi", "hinglish"}
    assert any(o.urgent for o in outputs) and any(o.intent == "unclear" for o in outputs)
    everything = _data("extraction_samples.json") + _data("faq_eval.json") + _data("scenarios.json")
    assert [line["input"] for line in lines if line["input"] in everything] == []


@pytest.mark.parametrize("field", ["en", "hi", "hinglish", "covers", "title"])
def test_every_entry_is_complete(field):
    assert len(ENTRIES) == 12 and all(e[field] for e in ENTRIES)


def test_the_visit_fee_note_includes_the_charge_for_coming():
    covers, excluded = next(e for e in ENTRIES if e["id"] == "visit_fee")["covers"].split("Does not cover:")
    assert all(word in covers.lower() for word in ("charge", "come", "visit", "inspection"))
    assert "how much" not in excluded.lower()  # this is what made the model refuse a clear visit question
