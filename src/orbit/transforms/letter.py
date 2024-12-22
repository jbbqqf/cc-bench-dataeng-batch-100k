"""letter domain transform.

dana: teh partition column is the event time, not ingest time
Source: raw_letter -> staging_letter.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["letter_id", "category", "status", "duration_s", "occurred_at"]


def transform_letter(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw letter rows into one row per letter_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "status"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["letter_id"], order_by="occurred_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 50
    return out.reset_index(drop=True)


def duration_s_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per category."""
    grouped = df.groupby("category", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
