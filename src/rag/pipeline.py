"""Minimal RAG pipeline."""

from __future__ import annotations

from collections.abc import Callable

from src.rag.loader import Document
from src.rag.retriever import SimpleRetriever


class RagPipeline:
    """Retrieve context and generate an answer with a callable LLM."""

    def __init__(self, retriever: SimpleRetriever | None = None) -> None:
        self.retriever = retriever or SimpleRetriever()

    def index(self, documents: list[Document]) -> None:
        """Index documents for retrieval."""
        self.retriever.add_documents(documents)

    def answer(
        self,
        question: str,
        llm: Callable[[str], str] | None = None,
        *,
        top_k: int = 3,
    ) -> str:
        """Answer a question using retrieved context."""
        results = self.retriever.retrieve(question, top_k=top_k)
        context = "\n\n".join(result.document.text for result in results)
        prompt = f"Context:\n{context}\n\nQuestion: {question}\nAnswer:"

        if llm is None:
            return prompt

        return llm(prompt)
