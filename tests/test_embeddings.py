"""Embedding adapter and fallback, with the network and local model stubbed."""

import httpx

from shramii import llm


def fake_post(sent, status=200):
    def post(url, headers, json, timeout):
        sent.append(json["input"])
        data = [{"index": i, "embedding": [0.0] * 768} for i in range(len(json["input"]))]
        return httpx.Response(status, json={"data": data}, request=httpx.Request("POST", url))

    return post


class FakeLocal:
    seen: list = []

    def embed_documents(self, texts):
        self.seen.extend(texts)
        return [[1.0] * 384 for _ in texts]

    def embed_query(self, text):
        return self.embed_documents([text])[0]


def test_prefixes_are_added_exactly_once(monkeypatch):
    sent = []
    monkeypatch.setenv("SARVAM_API_KEY", "not-a-real-key")
    monkeypatch.setattr(httpx, "post", fake_post(sent))
    embedder = llm.SarvamGemmaEmbeddings()
    embedder.embed_documents(["Visit fee", "title: Fee | text: Rs 299"], ["Fees", None])
    embedder.embed_query("task: search result | query: kitna?")
    assert sent == [["title: Fees | text: Visit fee", "title: Fee | text: Rs 299"],
                    ["task: search result | query: kitna?"]]


def test_404_falls_back_without_prefixes(monkeypatch):
    monkeypatch.setenv("SARVAM_API_KEY", "not-a-real-key")
    monkeypatch.setattr(httpx, "post", fake_post([], status=404))
    monkeypatch.setattr(llm, "LocalEmbeddings", FakeLocal)
    result = llm.embed_with_fallback(["Visit fee"], "kitna?")
    assert result["provider"] == llm.FALLBACK_MODEL
    assert result["primary_failure"] == "HTTP 404"
    assert FakeLocal.seen == ["Visit fee", "kitna?"]
