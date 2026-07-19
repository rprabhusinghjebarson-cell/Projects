"""FAISS RAG retriever for wellness guide PDFs."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from pypdf import PdfReader

try:
    from langchain_text_splitters import RecursiveCharacterTextSplitter
except ImportError:  # pragma: no cover - compatibility fallback
    from langchain.text_splitter import RecursiveCharacterTextSplitter

from src.rag.hash_embeddings import HashEmbeddings

DEFAULT_GUIDE_FILES = [
    "recovery_guide.pdf",
    "sleep_guide.pdf",
    "workout_guide.pdf",
]


@dataclass(frozen=True, slots=True)
class RetrievedChunk:
    """Retrieved RAG chunk with citation metadata."""

    text: str
    source: str
    page: int
    score: float

    @property
    def citation(self) -> str:
        """Return a human-readable citation."""
        return f"{self.source}, page {self.page}"

    def as_dict(self) -> dict[str, object]:
        """Return a serializable dictionary."""
        return {
            "text": self.text,
            "source": self.source,
            "page": self.page,
            "score": self.score,
            "citation": self.citation,
        }


class WellnessRetriever:
    """Build, persist, and query a local FAISS wellness knowledge base."""

    def __init__(
        self,
        data_dir: str | Path = "data",
        vector_db_dir: str | Path = "vector_db/faiss_wellness",
        guide_files: list[str] | None = None,
    ) -> None:
        self.data_dir = Path(data_dir)
        self.vector_db_dir = Path(vector_db_dir)
        self.guide_files = guide_files or DEFAULT_GUIDE_FILES
        self.embeddings = HashEmbeddings()

    def ensure_vector_store(self, *, force_rebuild: bool = False) -> FAISS:
        """Load an existing FAISS index or build one from local PDF guides."""
        index_file = self.vector_db_dir / "index.faiss"
        if index_file.exists() and not force_rebuild:
            return FAISS.load_local(
                str(self.vector_db_dir),
                self.embeddings,
                allow_dangerous_deserialization=True,
            )

        documents = self._load_pdf_documents()
        if not documents:
            raise FileNotFoundError(
                f"No wellness guide PDFs found in {self.data_dir}. Expected: {self.guide_files}"
            )

        splitter = RecursiveCharacterTextSplitter(chunk_size=900, chunk_overlap=160)
        chunks = splitter.split_documents(documents)
        vector_store = FAISS.from_documents(chunks, self.embeddings)
        self.vector_db_dir.mkdir(parents=True, exist_ok=True)
        vector_store.save_local(str(self.vector_db_dir))
        return vector_store

    def retrieve(self, query: str, *, top_k: int = 3) -> list[RetrievedChunk]:
        """Retrieve top-k wellness guidance chunks with citations."""
        vector_store = self.ensure_vector_store()
        results = vector_store.similarity_search_with_score(query, k=top_k)
        return [
            RetrievedChunk(
                text=document.page_content,
                source=str(document.metadata.get("source", "unknown")),
                page=int(document.metadata.get("page", 0)),
                score=float(score),
            )
            for document, score in results
        ]

    def _load_pdf_documents(self) -> list[Document]:
        """Read configured PDF guides into LangChain documents."""
        documents: list[Document] = []
        for file_name in self.guide_files:
            path = self.data_dir / file_name
            if not path.exists():
                continue

            reader = PdfReader(str(path))
            for page_index, page in enumerate(reader.pages, start=1):
                text = (page.extract_text() or "").strip()
                if text:
                    documents.append(
                        Document(
                            page_content=text,
                            metadata={"source": file_name, "page": page_index},
                        )
                    )
        return documents
