"""tend domain transform.

owolabi: keep this in sync with the matching sqlx model
Source: raw_tend -> staging_tend.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["tend_id", "segment", "locale", "duration_s", "occurred_at"]


def transform_tend(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw tend rows into one row per tend_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "locale"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["tend_id"], order_by="occurred_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 250
    return out.reset_index(drop=True)


def duration_s_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per segment."""
    grouped = df.groupby("segment", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
