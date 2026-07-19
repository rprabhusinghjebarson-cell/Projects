"""Deterministic recovery score calculation."""

from __future__ import annotations

from dataclasses import dataclass

import pandas as pd

from src.analytics.baseline import BaselineMetrics


@dataclass(frozen=True, slots=True)
class RecoveryAnalysis:
    """Recovery score output from deterministic wearable analysis."""

    recovery_score: int
    recovery_level: str
    reason_codes: list[str]
    key_signals: list[str]
    recommendation_category: str

    def as_dict(self) -> dict[str, object]:
        """Return a serializable dictionary."""
        return {
            "recovery_score": self.recovery_score,
            "recovery_level": self.recovery_level,
            "reason_codes": self.reason_codes,
            "key_signals": self.key_signals,
            "recommendation_category": self.recommendation_category,
        }


def _ratio_above(value: float, baseline: float) -> float:
    """Return percent above baseline as a ratio."""
    if baseline <= 0:
        return 0.0
    return (value - baseline) / baseline


def _ratio_below(value: float, baseline: float) -> float:
    """Return percent below baseline as a ratio."""
    if baseline <= 0:
        return 0.0
    return (baseline - value) / baseline


def _level(score: int) -> tuple[str, str]:
    """Map numeric score to recovery level and workout path."""
    if score >= 80:
        return "High recovery", "planned_or_moderate_training"
    if score >= 60:
        return "Medium recovery", "reduced_volume"
    return "Low recovery", "active_recovery_or_rest"


def calculate_recovery_score(latest: pd.Series, baseline: BaselineMetrics) -> RecoveryAnalysis:
    """Calculate recovery score from wearable metrics.

    The LLM must not calculate this. The scoring logic is deterministic:
    start from 100 and subtract points for lower sleep, elevated resting HR,
    lower HRV, high stress, high training load, high awake time, and unusually
    high steps.
    """
    score = 100
    reason_codes: list[str] = []
    key_signals: list[str] = []

    sleep = float(latest["sleep_duration_minutes"])
    sleep_gap = baseline.sleep_baseline - sleep
    if sleep_gap > 60:
        score -= 15
        reason_codes.append("SLEEP_MORE_THAN_60_MIN_BELOW_BASELINE")
    elif sleep_gap >= 30:
        score -= 10
        reason_codes.append("SLEEP_30_TO_60_MIN_BELOW_BASELINE")
    key_signals.append(
        f"Sleep {sleep / 60:.1f}h vs 14-day baseline {baseline.sleep_baseline / 60:.1f}h"
    )

    resting_hr = float(latest["resting_heart_rate"])
    resting_hr_above = _ratio_above(resting_hr, baseline.resting_hr_baseline)
    if resting_hr_above > 0.10:
        score -= 15
        reason_codes.append("RESTING_HR_MORE_THAN_10_PERCENT_ABOVE_BASELINE")
    elif resting_hr_above > 0.05:
        score -= 8
        reason_codes.append("RESTING_HR_5_TO_10_PERCENT_ABOVE_BASELINE")
    key_signals.append(
        f"Resting HR {resting_hr:.0f} bpm vs 14-day baseline {baseline.resting_hr_baseline:.0f} bpm"
    )

    hrv = float(latest["hrv"])
    hrv_below = _ratio_below(hrv, baseline.hrv_baseline)
    if hrv_below > 0.25:
        score -= 15
        reason_codes.append("HRV_MORE_THAN_25_PERCENT_BELOW_BASELINE")
    elif hrv_below > 0.15:
        score -= 10
        reason_codes.append("HRV_MORE_THAN_15_PERCENT_BELOW_BASELINE")
    key_signals.append(f"HRV {hrv:.0f} ms vs 14-day baseline {baseline.hrv_baseline:.0f} ms")

    stress = float(latest["stress_score"])
    if stress >= 75:
        score -= 10
        reason_codes.append("STRESS_SCORE_HIGH")
    elif stress >= 65:
        score -= 5
        reason_codes.append("STRESS_SCORE_MODERATELY_HIGH")
    key_signals.append(f"Stress score {stress:.0f}")

    training_load = float(latest["training_load"])
    intensity = str(latest.get("workout_intensity", "")).strip().lower()
    high_training_load = (
        training_load > baseline.training_load_baseline * 1.20
        or training_load >= 80
        or intensity in {"high", "very high", "hard"}
    )
    if high_training_load:
        score -= 10
        reason_codes.append("TRAINING_LOAD_HIGH")
    key_signals.append(
        f"Training load {training_load:.0f} vs 7-day baseline {baseline.training_load_baseline:.0f}"
    )

    awake_minutes = float(latest["awake_minutes"])
    if awake_minutes >= 60:
        score -= 5
        reason_codes.append("AWAKE_TIME_DURING_SLEEP_HIGH")
    key_signals.append(f"Awake time during sleep {awake_minutes:.0f} min")

    steps = float(latest["steps"])
    if baseline.steps_7d_avg > 0 and steps > baseline.steps_7d_avg * 1.40:
        score -= 5
        reason_codes.append("STEPS_UNUSUALLY_HIGH")
    key_signals.append(f"Steps {steps:.0f} vs 7-day baseline {baseline.steps_7d_avg:.0f}")

    score = max(0, min(100, score))
    recovery_level, category = _level(score)

    if not reason_codes:
        reason_codes.append("NO_MAJOR_RECOVERY_FLAGS")

    return RecoveryAnalysis(
        recovery_score=score,
        recovery_level=recovery_level,
        reason_codes=reason_codes,
        key_signals=key_signals,
        recommendation_category=category,
    )
