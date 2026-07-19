"""Single-workflow MVP pipeline for wellness recovery recommendations."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from typing import IO, Any

import pandas as pd
from dotenv import load_dotenv

from src.analytics.baseline import BaselineMetrics, calculate_baselines
from src.analytics.recovery_score import RecoveryAnalysis, calculate_recovery_score
from src.analytics.wearable_loader import latest_row, load_wearable_csv
from src.llm.client import LLMGeneration, WellnessLLM
from src.llm.prompt_builder import (
    build_wellness_prompt,
    format_fallback_response,
    format_safety_block_response,
)
from src.rag.wellness_retriever import RetrievedChunk, WellnessRetriever
from src.safety.checker import SafetyResult, check_safety
from src.utils.logging_utils import append_interaction_log


@dataclass(frozen=True, slots=True)
class WellnessPipelineResult:
    """Complete result returned by the MVP pipeline."""

    question: str
    dataframe: pd.DataFrame | None
    latest_metrics: pd.Series | None
    baseline: BaselineMetrics | None
    recovery: RecoveryAnalysis | None
    safety: SafetyResult
    retrieved_chunks: list[RetrievedChunk]
    generation: LLMGeneration


class WellnessRecoveryPipeline:
    """Plain Python workflow: safety -> analytics -> RAG -> LLM -> logging."""

    def __init__(
        self,
        *,
        data_dir: str | Path | None = None,
        vector_db_dir: str | Path | None = None,
        log_path: str | Path | None = None,
        llm_provider: str | None = None,
    ) -> None:
        load_dotenv()
        self.data_dir = Path(data_dir or os.getenv("WELLNESS_DATA_DIR", "data"))
        self.vector_db_dir = Path(
            vector_db_dir or os.getenv("WELLNESS_VECTOR_DB_DIR", "vector_db/faiss_wellness")
        )
        self.log_path = Path(log_path or os.getenv("WELLNESS_LOG_PATH", "logs.csv"))
        self.llm = WellnessLLM(provider=llm_provider)
        self.retriever = WellnessRetriever(
            data_dir=self.data_dir,
            vector_db_dir=self.vector_db_dir,
        )

    def run(
        self, question: str, csv_source: str | Path | IO[Any] | None = None
    ) -> WellnessPipelineResult:
        """Run the complete MVP workflow for one user question."""
        safety = check_safety(question)
        if safety.is_blocked:
            response = format_safety_block_response(safety.message, safety.matched_reason_codes)
            generation = LLMGeneration(text=response, provider="safety_guardrail", model="none")
            append_interaction_log(
                log_path=self.log_path,
                question=question,
                recovery=None,
                retrieved_chunks=[],
                response_text=response,
                safety_status="blocked",
                provider=generation.provider,
                model=generation.model,
            )
            return WellnessPipelineResult(
                question=question,
                dataframe=None,
                latest_metrics=None,
                baseline=None,
                recovery=None,
                safety=safety,
                retrieved_chunks=[],
                generation=generation,
            )

        source = csv_source or self.data_dir / "wearable_metrics.csv"
        dataframe = load_wearable_csv(source)
        latest = latest_row(dataframe)
        baseline = calculate_baselines(dataframe)
        recovery = calculate_recovery_score(latest, baseline)

        retrieval_query = (
            f"{question}\n"
            f"Recovery level: {recovery.recovery_level}\n"
            f"Reason codes: {', '.join(recovery.reason_codes)}\n"
            f"Recommendation path: {recovery.recommendation_category}"
        )
        retrieved_chunks = self.retriever.retrieve(retrieval_query, top_k=3)

        prompt = build_wellness_prompt(
            question=question,
            latest=latest,
            baseline=baseline,
            recovery=recovery,
            retrieved_chunks=retrieved_chunks,
        )
        fallback_text = format_fallback_response(recovery, retrieved_chunks)
        generation = self.llm.generate(prompt=prompt, fallback_text=fallback_text)

        append_interaction_log(
            log_path=self.log_path,
            question=question,
            recovery=recovery,
            retrieved_chunks=retrieved_chunks,
            response_text=generation.text,
            safety_status="passed",
            provider=generation.provider,
            model=generation.model,
        )

        return WellnessPipelineResult(
            question=question,
            dataframe=dataframe,
            latest_metrics=latest,
            baseline=baseline,
            recovery=recovery,
            safety=safety,
            retrieved_chunks=retrieved_chunks,
            generation=generation,
        )
