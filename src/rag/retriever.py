"""Retriever wrapper."""

from __future__ import annotations

from src.rag.embeddings import HashEmbeddings
from src.rag.loader import Document
from src.rag.vector_store import InMemoryVectorStore, SearchResult


class SimpleRetriever:
    """Embed, store, and retrieve local text chunks."""

    def __init__(self, embedding_model: HashEmbeddings | None = None) -> None:
        self.embedding_model = embedding_model or HashEmbeddings()
        self.vector_store = InMemoryVectorStore()

    def add_documents(self, documents: list[Document]) -> None:
        """Add documents to the retriever."""
        vectors = self.embedding_model.embed_many([document.text for document in documents])
        self.vector_store.add(documents, vectors)

    def retrieve(self, query: str, *, top_k: int = 3) -> list[SearchResult]:
        """Retrieve relevant documents."""
        query_vector = self.embedding_model.embed(query)
        return self.vector_store.search(query_vector, top_k=top_k)
