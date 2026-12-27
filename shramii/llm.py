"""Chat and embedding clients. Swap providers here only."""

import math

import httpx
from langchain_core.embeddings import Embeddings

from shramii import config
from shramii.models import CustomerReply

CHAT_MODEL = "sarvam-105b"
EMBED_MODEL = "embeddinggemma-2"
FALLBACK_MODEL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
EMBED_URL = "https://api.sarvam.ai/v2/embeddings"
QUERY_PREFIX = "task: search result | query: "


def structured_model(schema, include_raw: bool = False):
    """Structured chat model. SDK retries are off: the caller owns the retry."""
    from langchain_sarvam import ChatSarvam

    config.require("SARVAM_API_KEY")
    llm = ChatSarvam(
        model=CHAT_MODEL,
        temperature=0,
        max_retries=0,
        model_kwargs={"request_options": {"timeout_in_seconds": 15, "max_retries": 0}},
    )
    return llm.with_structured_output(schema, method="json_schema", include_raw=include_raw)


def chat_model(include_raw: bool = False):
    return structured_model(CustomerReply, include_raw)


def document_text(passage: str, title: str | None = None) -> str:
    if passage.startswith("title: ") and " | text: " in passage:
        return passage
    return f"title: {title or 'none'} | text: {passage}"


def query_text(question: str) -> str:
    return question if question.startswith(QUERY_PREFIX) else QUERY_PREFIX + question


class SarvamGemmaEmbeddings(Embeddings):
    """embeddinggemma-2 over POST /v2/embeddings, with the section 8 prefixes."""

    size = 768

    def _embed(self, inputs: list[str]) -> list[list[float]]:
        response = httpx.post(
            EMBED_URL,
            headers={"Authorization": f"Bearer {config.require('SARVAM_API_KEY')}"},
            json={"model": EMBED_MODEL, "input": inputs},
            timeout=15,
        )
        response.raise_for_status()
        data = sorted(response.json()["data"], key=lambda item: item["index"])
        vectors = [item["embedding"] for item in data]
        if len(vectors) != len(inputs) or any(
            len(v) != self.size or not all(math.isfinite(x) for x in v) for v in vectors
        ):
            raise ValueError(f"expected {len(inputs)} vectors of {self.size} finite values")
        return vectors

    def embed_documents(self, texts: list[str], titles: list[str] | None = None) -> list[list[float]]:
        titles = titles or [None] * len(texts)
        return self._embed([document_text(t, title) for t, title in zip(texts, titles)])

    def embed_query(self, text: str) -> list[float]:
        return self._embed([query_text(text)])[0]


class LocalEmbeddings(Embeddings):
    """Fallback model on this machine. It takes no Gemma prefixes."""

    def __init__(self):
        from fastembed import TextEmbedding

        self.model = TextEmbedding(FALLBACK_MODEL, cache_dir=str(config.ROOT / ".tools" / "fastembed"))

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        return [vector.tolist() for vector in self.model.embed(texts)]

    def embed_query(self, text: str) -> list[float]:
        return self.embed_documents([text])[0]


def embed_with_fallback(documents: list[str], question: str) -> dict:
    """Embed documents and query with one provider, so the vectors are comparable."""
    failure = None
    provider, embedder = EMBED_MODEL, SarvamGemmaEmbeddings()
    try:
        vectors = embedder.embed_documents(documents)
        query = embedder.embed_query(question)
    except Exception as error:  # 404, timeout, bad response: use the local model
        status = getattr(getattr(error, "response", None), "status_code", None)
        failure = f"HTTP {status}" if status else f"{type(error).__name__}: {config.redact(error)[:200]}"
        provider, embedder = FALLBACK_MODEL, LocalEmbeddings()
        vectors = embedder.embed_documents(documents)
        query = embedder.embed_query(question)
    return {"provider": provider, "documents": vectors, "query": query, "primary_failure": failure}
