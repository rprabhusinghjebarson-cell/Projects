"""Baseline calculations for wearable metrics."""

from __future__ import annotations

from dataclasses import dataclass

import pandas as pd

from src.analytics.wearable_loader import DATE_COLUMN


@dataclass(frozen=True, slots=True)
class BaselineMetrics:
    """Recent rolling baselines used for recovery comparison."""

    sleep_7d_avg: float
    sleep_14d_avg: float
    resting_hr_7d_avg: float
    resting_hr_14d_avg: float
    hrv_7d_avg: float
    hrv_14d_avg: float
    training_load_7d_avg: float
    training_load_14d_avg: float
    stress_7d_avg: float
    steps_7d_avg: float

    @property
    def sleep_baseline(self) -> float:
        """Primary sleep baseline in minutes."""
        return self.sleep_14d_avg

    @property
    def resting_hr_baseline(self) -> float:
        """Primary resting heart-rate baseline."""
        return self.resting_hr_14d_avg

    @property
    def hrv_baseline(self) -> float:
        """Primary HRV baseline."""
        return self.hrv_14d_avg

    @property
    def training_load_baseline(self) -> float:
        """Primary training load baseline."""
        return self.training_load_7d_avg

    def as_dict(self) -> dict[str, float]:
        """Return a serializable dictionary."""
        return {
            "sleep_7d_avg": self.sleep_7d_avg,
            "sleep_14d_avg": self.sleep_14d_avg,
            "resting_hr_7d_avg": self.resting_hr_7d_avg,
            "resting_hr_14d_avg": self.resting_hr_14d_avg,
            "hrv_7d_avg": self.hrv_7d_avg,
            "hrv_14d_avg": self.hrv_14d_avg,
            "training_load_7d_avg": self.training_load_7d_avg,
            "training_load_14d_avg": self.training_load_14d_avg,
            "stress_7d_avg": self.stress_7d_avg,
            "steps_7d_avg": self.steps_7d_avg,
        }


def _window_average(df: pd.DataFrame, column: str, window: int) -> float:
    """Return the trailing window average before the latest day when possible."""
    ordered = df.sort_values(DATE_COLUMN)
    history = ordered.iloc[:-1] if len(ordered) > 1 else ordered
    window_values = history[column].tail(window)
    return float(window_values.mean())


def calculate_baselines(df: pd.DataFrame) -> BaselineMetrics:
    """Calculate 7-day and 14-day baselines for key wearable metrics."""
    required_columns = [
        "sleep_duration_minutes",
        "resting_heart_rate",
        "hrv",
        "training_load",
        "stress_score",
        "steps",
    ]
    missing = [column for column in required_columns if column not in df.columns]
    if missing:
        raise ValueError(f"Missing columns for baseline calculation: {', '.join(missing)}")

    return BaselineMetrics(
        sleep_7d_avg=_window_average(df, "sleep_duration_minutes", 7),
        sleep_14d_avg=_window_average(df, "sleep_duration_minutes", 14),
        resting_hr_7d_avg=_window_average(df, "resting_heart_rate", 7),
        resting_hr_14d_avg=_window_average(df, "resting_heart_rate", 14),
        hrv_7d_avg=_window_average(df, "hrv", 7),
        hrv_14d_avg=_window_average(df, "hrv", 14),
        training_load_7d_avg=_window_average(df, "training_load", 7),
        training_load_14d_avg=_window_average(df, "training_load", 14),
        stress_7d_avg=_window_average(df, "stress_score", 7),
        steps_7d_avg=_window_average(df, "steps", 7),
    )
