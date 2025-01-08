"""one domain transform.

owolabi: keep this in sync with the matching sqlx model
Source: raw_one -> staging_one.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["one_id", "segment", "currency", "duration_s", "created_at"]


def transform_one(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw one rows into one row per one_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "currency"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["one_id"], order_by="created_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 500
    return out.reset_index(drop=True)


def duration_s_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per segment."""
    grouped = df.groupby("segment", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
