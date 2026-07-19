"""Prompt construction and deterministic fallback formatting."""

from __future__ import annotations

import json

import pandas as pd

from src.analytics.baseline import BaselineMetrics
from src.analytics.recovery_score import RecoveryAnalysis
from src.rag.wellness_retriever import RetrievedChunk
from src.safety.checker import SAFETY_DISCLAIMER


def _compact_latest_metrics(latest: pd.Series) -> dict[str, object]:
    """Return key latest metrics for prompt/log display."""
    return {
        "date": str(latest["date"].date() if hasattr(latest["date"], "date") else latest["date"]),
        "sleep_duration_minutes": float(latest["sleep_duration_minutes"]),
        "deep_sleep_minutes": float(latest["deep_sleep_minutes"]),
        "rem_sleep_minutes": float(latest["rem_sleep_minutes"]),
        "awake_minutes": float(latest["awake_minutes"]),
        "resting_heart_rate": float(latest["resting_heart_rate"]),
        "hrv": float(latest["hrv"]),
        "stress_score": float(latest["stress_score"]),
        "training_load": float(latest["training_load"]),
        "workout_type": str(latest["workout_type"]),
        "workout_intensity": str(latest["workout_intensity"]),
        "steps": float(latest["steps"]),
    }


def build_wellness_prompt(
    question: str,
    latest: pd.Series,
    baseline: BaselineMetrics,
    recovery: RecoveryAnalysis,
    retrieved_chunks: list[RetrievedChunk],
) -> str:
    """Build the final LLM prompt from computed facts and retrieved context."""
    retrieved_context = "\n\n".join(
        f"[{index}] Citation: {chunk.citation}\n{chunk.text}"
        for index, chunk in enumerate(retrieved_chunks, start=1)
    )

    return f"""
You are an AI Wellness Recovery & Workout Readiness Agent.

Safety boundary:
- You are not a doctor.
- Do not diagnose illness.
- Do not prescribe medication.
- Do not claim wearable sleep stages are clinically exact.
- Give wellness guidance only.
- If serious symptoms are mentioned, recommend avoiding exercise and seeking qualified medical support.

User question:
{question}

Latest wearable metrics:
{json.dumps(_compact_latest_metrics(latest), indent=2)}

Baseline metrics:
{json.dumps(baseline.as_dict(), indent=2)}

Deterministic recovery analysis calculated by Python:
{json.dumps(recovery.as_dict(), indent=2)}

Retrieved wellness guidance:
{retrieved_context}

Return a concise answer with exactly these headings:
Recovery Level
Recovery Score
Key Signals
Reason Codes
Workout Recommendation
Retrieved Guidance
Safety Disclaimer

Workout recommendation rules:
- High recovery: planned workout or moderate-to-intense training can be reasonable.
- Medium recovery: reduce volume by about 20-30%, avoid training to failure, use longer rest.
- Low recovery: active recovery, mobility, easy walking, or rest; avoid HIIT and max effort.
- Always reference the retrieved guidance and cite source/page names.
""".strip()


def format_fallback_response(
    recovery: RecoveryAnalysis,
    retrieved_chunks: list[RetrievedChunk],
) -> str:
    """Create a deterministic response if no LLM API key is configured."""
    if recovery.recovery_score >= 80:
        workout = (
            "You can follow your planned workout or a moderate-to-intense session, "
            "with a proper warm-up and attention to how you feel."
        )
    elif recovery.recovery_score >= 60:
        workout = (
            "Do a modified session: reduce volume by 20-30%, avoid training to failure, "
            "increase rest periods, and stop if symptoms or unusual fatigue appear."
        )
    else:
        workout = (
            "Avoid HIIT, max-effort lifting, sprints, or training to failure today. "
            "Choose 20-30 minutes of easy walking, light mobility, stretching, hydration, "
            "and an earlier wind-down."
        )

    guidance_lines = [
        f"- {chunk.citation}: {chunk.text[:240].replace(chr(10), ' ')}..."
        for chunk in retrieved_chunks
    ]
    guidance = "\n".join(guidance_lines) if guidance_lines else "- No guidance retrieved."

    return f"""
Recovery Level
{recovery.recovery_level}

Recovery Score
{recovery.recovery_score}/100

Key Signals
{chr(10).join(f"- {signal}" for signal in recovery.key_signals)}

Reason Codes
{chr(10).join(f"- {code}" for code in recovery.reason_codes)}

Workout Recommendation
{workout}

Retrieved Guidance
{guidance}

Safety Disclaimer
{SAFETY_DISCLAIMER}
""".strip()


def format_safety_block_response(message: str, reason_codes: list[str]) -> str:
    """Format a blocked safety response with the required headings."""
    return f"""
Recovery Level
Safety block

Recovery Score
Not applicable because warning symptoms were detected.

Key Signals
- User message mentioned warning symptoms that require stopping workout planning.

Reason Codes
{chr(10).join(f"- {code}" for code in reason_codes)}

Workout Recommendation
Do not exercise right now. Please seek advice from a qualified medical professional. If symptoms are severe or urgent, seek urgent care.

Retrieved Guidance
Safety guardrail triggered before RAG retrieval. No workout guidance was retrieved because exercise recommendation must stop.

Safety Disclaimer
{message}
""".strip()
