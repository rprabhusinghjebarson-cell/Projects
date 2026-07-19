"""Streamlit UI for the AI Wellness Recovery & Workout Readiness Agent."""

from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
import streamlit as st
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.wellness_pipeline import WellnessRecoveryPipeline  # noqa: E402

load_dotenv(PROJECT_ROOT / ".env", override=True)

EXAMPLE_QUERIES = [
    "Should I do HIIT today?",
    "Why am I tired?",
    "Explain my HRV",
    "Update today's workout",
    "High stress day",
]


def _latest_metrics_dataframe(latest: pd.Series | None) -> pd.DataFrame:
    """Return a compact dataframe for the latest metrics panel."""
    if latest is None:
        return pd.DataFrame()

    fields = [
        "date",
        "sleep_duration_minutes",
        "deep_sleep_minutes",
        "rem_sleep_minutes",
        "awake_minutes",
        "resting_heart_rate",
        "hrv",
        "stress_score",
        "training_load",
        "workout_type",
        "workout_intensity",
        "steps",
    ]
    rows = [{"metric": field, "value": latest.get(field, "")} for field in fields]
    return pd.DataFrame(rows)


def main() -> None:
    """Render the Streamlit app."""
    st.set_page_config(
        page_title="AI Wellness Recovery Agent",
        page_icon="💪",
        layout="wide",
    )

    st.title("AI Wellness Recovery & Workout Readiness Agent")
    st.caption(
        "Explainable IITM Pravartak MVP: wearable analytics + deterministic safety/scoring + FAISS RAG + LLM summary."
    )

    with st.sidebar:
        st.header("Settings")
        provider = st.selectbox("LLM provider", ["auto", "openai", "gemini"], index=0)
        force_rebuild = st.button("Rebuild FAISS index")
        st.info(
            "Add API keys in `.env`. Without keys, the app uses a deterministic local fallback response."
        )

    uploaded_csv = st.file_uploader("Upload wearable CSV", type=["csv"])

    st.subheader("Example queries")
    columns = st.columns(len(EXAMPLE_QUERIES))
    for column, query in zip(columns, EXAMPLE_QUERIES, strict=True):
        if column.button(query):
            st.session_state["question"] = query

    question = st.text_area(
        "Ask a wellness/workout readiness question",
        value=st.session_state.get("question", "Should I do HIIT today?"),
        height=90,
    )

    if st.button("Generate Recommendation", type="primary"):
        with st.spinner(
            "Analyzing wearable metrics, retrieving guidance, and generating response..."
        ):
            pipeline = WellnessRecoveryPipeline(
                data_dir=PROJECT_ROOT / "data",
                vector_db_dir=PROJECT_ROOT / "vector_db" / "faiss_wellness",
                log_path=PROJECT_ROOT / "logs.csv",
                llm_provider=provider,
            )
            if force_rebuild:
                pipeline.retriever.ensure_vector_store(force_rebuild=True)

            csv_source = (
                uploaded_csv
                if uploaded_csv is not None
                else PROJECT_ROOT / "data" / "wearable_metrics.csv"
            )
            result = pipeline.run(question=question, csv_source=csv_source)

        st.success(f"Generated with {result.generation.provider} / {result.generation.model}")

        if result.safety.is_blocked:
            st.error("Safety guardrail triggered. Workout recommendation stopped.")
        else:
            st.subheader("Latest Metrics")
            st.dataframe(_latest_metrics_dataframe(result.latest_metrics), use_container_width=True)

            if result.recovery:
                score_col, level_col = st.columns(2)
                score_col.metric("Recovery Score", f"{result.recovery.recovery_score}/100")
                level_col.metric("Recovery Level", result.recovery.recovery_level)

                st.subheader("Reason Codes")
                st.write(result.recovery.reason_codes)

        st.subheader("Retrieved Context")
        if result.retrieved_chunks:
            for index, chunk in enumerate(result.retrieved_chunks, start=1):
                with st.expander(f"Chunk {index}: {chunk.citation}"):
                    st.write(chunk.text)
                    st.caption(f"FAISS distance: {chunk.score:.4f}")
        else:
            st.write("No retrieved context because safety guardrail stopped workout planning.")

        st.subheader("Final Recommendation")
        st.markdown(result.generation.text)

        st.caption(f"Interaction logged to `{PROJECT_ROOT / 'logs.csv'}`")


if __name__ == "__main__":
    main()
