"""CSV logging for MVP traceability."""

from __future__ import annotations

import csv
import json
from datetime import UTC, datetime
from pathlib import Path

from src.analytics.recovery_score import RecoveryAnalysis
from src.rag.wellness_retriever import RetrievedChunk


def append_interaction_log(
    *,
    log_path: str | Path,
    question: str,
    recovery: RecoveryAnalysis | None,
    retrieved_chunks: list[RetrievedChunk],
    response_text: str,
    safety_status: str,
    provider: str,
    model: str,
) -> None:
    """Append one interaction to logs.csv."""
    path = Path(log_path)
    path.parent.mkdir(parents=True, exist_ok=True) if path.parent != Path(".") else None

    fieldnames = [
        "timestamp",
        "question",
        "recovery_score",
        "recovery_level",
        "reason_codes",
        "retrieved_chunks",
        "safety_status",
        "llm_provider",
        "llm_model",
        "llm_response",
    ]

    row = {
        "timestamp": datetime.now(UTC).isoformat(),
        "question": question,
        "recovery_score": recovery.recovery_score if recovery else "",
        "recovery_level": recovery.recovery_level if recovery else "Safety block",
        "reason_codes": json.dumps(recovery.reason_codes if recovery else []),
        "retrieved_chunks": json.dumps([chunk.as_dict() for chunk in retrieved_chunks]),
        "safety_status": safety_status,
        "llm_provider": provider,
        "llm_model": model,
        "llm_response": response_text,
    }

    file_exists = path.exists()
    with path.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        if not file_exists:
            writer.writeheader()
        writer.writerow(row)
