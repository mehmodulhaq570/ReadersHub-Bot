import os

os.environ.setdefault("ANONYMIZED_TELEMETRY", "False")

import httpx
import chromadb
from chromadb.config import Settings as ChromaSettings
from chromadb.api.types import Documents, EmbeddingFunction, Embeddings

from backend.config import settings


class OllamaEmbeddingFunction(EmbeddingFunction):
    def __call__(self, input: Documents) -> Embeddings:
        embeddings: list[list[float]] = []
        with httpx.Client(timeout=120) as client:
            for text in input:
                response = client.post(
                    f"{settings.ollama_base_url}/api/embeddings",
                    json={"model": settings.embedding_model, "prompt": text},
                )
                response.raise_for_status()
                embeddings.append(response.json()["embedding"])
        return embeddings


class ArticleVectorStore:
    def __init__(self) -> None:
        self.client = chromadb.PersistentClient(
            path=settings.chroma_path,
            settings=ChromaSettings(anonymized_telemetry=False),
        )
        self.embedding_function = self._create_embedding_function()
        self.collection = self.client.get_or_create_collection(
            name="readershub_articles",
            embedding_function=self.embedding_function,
        )

    def _create_embedding_function(self) -> EmbeddingFunction:
        provider = settings.embedding_provider.lower().strip()
        if provider == "ollama":
            return OllamaEmbeddingFunction()
        raise ValueError(f"Unsupported embedding provider: {settings.embedding_provider}")

    def search(self, query: str, limit: int = 5) -> list[dict]:
        results = self.collection.query(query_texts=[query], n_results=limit)
        documents = results.get("documents", [[]])[0]
        metadatas = results.get("metadatas", [[]])[0]

        return [
            {
                "text": document,
                "title": metadata.get("title", "Untitled"),
                "url": metadata.get("url", ""),
            }
            for document, metadata in zip(documents, metadatas)
        ]

    def add_chunks(self, chunks: list[dict]) -> None:
        if not chunks:
            return

        self.collection.upsert(
            ids=[chunk["id"] for chunk in chunks],
            documents=[chunk["text"] for chunk in chunks],
            metadatas=[
                {"title": chunk["title"], "url": chunk["url"]}
                for chunk in chunks
            ],
        )
