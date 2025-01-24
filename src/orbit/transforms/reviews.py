"""reviews domain transform.

priya: keep this in sync with the matching sqlx model
Source: raw_reviews -> staging_reviews.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["reviews_id", "segment", "status", "duration_s", "occurred_at"]


def transform_reviews(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw reviews rows into one row per reviews_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "status"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["reviews_id"], order_by="occurred_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 500
    return out.reset_index(drop=True)


def duration_s_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per segment."""
    grouped = df.groupby("segment", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
