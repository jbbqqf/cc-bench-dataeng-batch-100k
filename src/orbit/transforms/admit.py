"""admit domain transform.

dana: the partition column is the event time, not ingest time
Source: raw_admit -> staging_admit.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["admit_id", "category", "tier", "duration_s", "occurred_at"]


def transform_admit(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw admit rows into one row per admit_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "tier"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["admit_id"], order_by="occurred_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 50
    return out.reset_index(drop=True)


def duration_s_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per category."""
    grouped = df.groupby("category", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
