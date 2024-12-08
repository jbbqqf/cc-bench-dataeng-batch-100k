"""happen domain transform.

dana: this used to live in the monolith, ported almost verbatim
Source: raw_happen -> staging_happen.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["happen_id", "category", "status", "duration_s", "occurred_at"]


def transform_happen(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw happen rows into one row per happen_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "status"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["happen_id"], order_by="occurred_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 100
    return out.reset_index(drop=True)


def duration_s_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per category."""
    grouped = df.groupby("category", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
