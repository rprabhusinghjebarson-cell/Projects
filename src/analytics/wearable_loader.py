"""Wearable CSV loading and cleaning utilities."""

from __future__ import annotations

from pathlib import Path
from typing import IO, Any

import pandas as pd

DATE_COLUMN = "date"

NUMERIC_COLUMNS = [
    "steps",
    "calories_burned",
    "resting_heart_rate",
    "average_heart_rate",
    "max_heart_rate",
    "hrv",
    "sleep_duration_minutes",
    "deep_sleep_minutes",
    "rem_sleep_minutes",
    "light_sleep_minutes",
    "awake_minutes",
    "sleep_score",
    "stress_score",
    "workout_minutes",
    "training_load",
    "mood_score",
    "fatigue_score",
]

CATEGORICAL_COLUMNS = ["workout_type", "workout_intensity"]


def load_wearable_csv(source: str | Path | IO[Any]) -> pd.DataFrame:
    """Load, clean, date-convert, and chronologically sort wearable CSV data.

    Missing numeric values are forward-filled, backward-filled, and finally
    median-filled. Missing categorical values are set to ``"unknown"``.
    """
    df = pd.read_csv(source)
    if DATE_COLUMN not in df.columns:
        raise ValueError("Wearable CSV must include a 'date' column.")

    df = df.copy()
    df[DATE_COLUMN] = pd.to_datetime(df[DATE_COLUMN], errors="coerce")
    df = df.dropna(subset=[DATE_COLUMN]).sort_values(DATE_COLUMN).reset_index(drop=True)

    for column in NUMERIC_COLUMNS:
        if column not in df.columns:
            df[column] = pd.NA
        df[column] = pd.to_numeric(df[column], errors="coerce")
        median = df[column].median(skipna=True)
        fill_value = 0.0 if pd.isna(median) else float(median)
        df[column] = df[column].ffill().bfill().fillna(fill_value)

    for column in CATEGORICAL_COLUMNS:
        if column not in df.columns:
            df[column] = "unknown"
        df[column] = df[column].fillna("unknown").astype(str).str.strip().replace("", "unknown")

    if df.empty:
        raise ValueError("Wearable CSV has no valid rows after cleaning.")

    return df


def latest_row(df: pd.DataFrame) -> pd.Series:
    """Return the most recent wearable row."""
    if df.empty:
        raise ValueError("Cannot read latest row from an empty dataframe.")
    return df.sort_values(DATE_COLUMN).iloc[-1]


def previous_row(df: pd.DataFrame) -> pd.Series | None:
    """Return the row before the latest row when available."""
    if len(df) < 2:
        return None
    return df.sort_values(DATE_COLUMN).iloc[-2]
