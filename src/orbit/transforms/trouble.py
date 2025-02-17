"""trouble domain transform.

owolabi: keep this in sync with the matching sqlx model
Source: raw_trouble -> staging_trouble.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["trouble_id", "category", "tier", "duration_s", "occurred_at"]


def transform_trouble(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw trouble rows into one row per trouble_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "tier"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["trouble_id"], order_by="occurred_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 250
    return out.reset_index(drop=True)


def duration_s_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per category."""
    grouped = df.groupby("category", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
