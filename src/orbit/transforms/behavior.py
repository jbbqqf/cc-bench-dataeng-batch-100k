"""behavior domain transform.

priya: keep this in sync with the matching sqlx model
Source: raw_behavior -> staging_behavior.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["behavior_id", "source", "currency", "duration_s", "created_at"]


def transform_behavior(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw behavior rows into one row per behavior_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "currency"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["behavior_id"], order_by="created_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 100
    return out.reset_index(drop=True)


def duration_s_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per source."""
    grouped = df.groupby("source", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
