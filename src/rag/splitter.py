"""Text chunking utilities."""

from __future__ import annotations

from src.rag.loader import Document


def split_text(text: str, *, chunk_size: int = 800, overlap: int = 120) -> list[str]:
    """Split text into overlapping character chunks."""
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")
    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be >= 0 and smaller than chunk_size")

    chunks: list[str] = []
    start = 0
    text = text.strip()
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end].strip())
        start = end - overlap
    return [chunk for chunk in chunks if chunk]


def split_documents(
    documents: list[Document], *, chunk_size: int = 800, overlap: int = 120
) -> list[Document]:
    """Split documents while preserving source metadata."""
    chunks: list[Document] = []
    for document in documents:
        for index, text in enumerate(
            split_text(document.text, chunk_size=chunk_size, overlap=overlap)
        ):
            chunks.append(
                Document(
                    text=text,
                    source=document.source,
                    metadata={**document.metadata, "chunk": str(index)},
                )
            )
    return chunks
