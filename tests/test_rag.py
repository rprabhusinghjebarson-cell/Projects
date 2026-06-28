from src.rag.loader import Document
from src.rag.pipeline import RagPipeline


def test_rag_pipeline_returns_prompt_without_llm() -> None:
    pipeline = RagPipeline()
    pipeline.index([Document(text="RAG means retrieval augmented generation.", source="test")])

    answer = pipeline.answer("What is RAG?")

    assert "Context:" in answer
    assert "Question: What is RAG?" in answer
