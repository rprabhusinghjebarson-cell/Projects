from pathlib import Path

import pandas as pd
from src.analytics.baseline import calculate_baselines
from src.analytics.recovery_score import calculate_recovery_score
from src.analytics.wearable_loader import latest_row, load_wearable_csv
from src.llm.prompt_builder import format_safety_block_response
from src.rag.hash_embeddings import HashEmbeddings
from src.safety.checker import check_safety


def test_wearable_loader_sorts_and_returns_latest(tmp_path: Path) -> None:
    csv_path = tmp_path / "wearable.csv"
    csv_path.write_text(
        "date,steps,resting_heart_rate,hrv,sleep_duration_minutes,training_load,stress_score,"
        "awake_minutes,deep_sleep_minutes,rem_sleep_minutes,light_sleep_minutes,workout_minutes,"
        "sleep_score,average_heart_rate,max_heart_rate,calories_burned,mood_score,fatigue_score,"
        "workout_type,workout_intensity\n"
        "2026-07-02,8000,70,40,420,50,45,20,70,90,240,30,80,90,140,2300,7,4,walk,low\n"
        "2026-07-01,,65,50,450,35,30,10,80,95,260,20,88,80,130,2200,8,2,rest,low\n",
        encoding="utf-8",
    )

    df = load_wearable_csv(csv_path)

    assert str(df.iloc[0]["date"].date()) == "2026-07-01"
    assert latest_row(df)["steps"] == 8000


def test_recovery_score_flags_low_recovery() -> None:
    df = load_wearable_csv("data/wearable_metrics.csv")
    latest = latest_row(df)
    baseline = calculate_baselines(df)

    recovery = calculate_recovery_score(latest, baseline)

    assert recovery.recovery_score < 60
    assert recovery.recovery_level == "Low recovery"
    assert "RESTING_HR_MORE_THAN_10_PERCENT_ABOVE_BASELINE" in recovery.reason_codes
    assert any(code.startswith("HRV_") for code in recovery.reason_codes)


def test_safety_checker_blocks_warning_symptoms() -> None:
    result = check_safety("I have chest tightness and dizziness. Should I still run?")

    assert result.is_blocked
    assert "CHEST_TIGHTNESS" in result.matched_reason_codes
    assert "DIZZINESS" in result.matched_reason_codes


def test_safety_block_output_contains_required_sections() -> None:
    text = format_safety_block_response("Stop exercise.", ["DIZZINESS"])

    for heading in [
        "Recovery Level",
        "Recovery Score",
        "Key Signals",
        "Reason Codes",
        "Workout Recommendation",
        "Retrieved Guidance",
        "Safety Disclaimer",
    ]:
        assert heading in text


def test_hash_embeddings_have_fixed_dimension() -> None:
    embedding = HashEmbeddings(dimensions=16)

    vector = embedding.embed_query("low recovery active recovery mobility")

    assert len(vector) == 16
    assert isinstance(vector[0], float)


def test_baseline_uses_history_before_latest() -> None:
    rows = []
    for day in range(1, 16):
        rows.append(
            {
                "date": pd.Timestamp(f"2026-07-{day:02d}"),
                "sleep_duration_minutes": 420,
                "resting_heart_rate": 60,
                "hrv": 50,
                "training_load": 40,
                "stress_score": 30,
                "steps": 8000,
            }
        )
    rows.append(
        {
            "date": pd.Timestamp("2026-07-16"),
            "sleep_duration_minutes": 100,
            "resting_heart_rate": 100,
            "hrv": 10,
            "training_load": 100,
            "stress_score": 90,
            "steps": 20000,
        }
    )

    baseline = calculate_baselines(pd.DataFrame(rows))

    assert baseline.sleep_14d_avg == 420
    assert baseline.resting_hr_14d_avg == 60
