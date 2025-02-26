"""within domain transform.

sofia: keep this in sync with the matching sqlx model
Source: raw_within -> staging_within.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["within_id", "region", "tier", "duration_s", "occurred_at"]


def transform_within(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw within rows into one row per within_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "tier"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["within_id"], order_by="occurred_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 500
    return out.reset_index(drop=True)


def duration_s_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per region."""
    grouped = df.groupby("region", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
