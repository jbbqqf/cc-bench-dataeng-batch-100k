"""leave domain transform.

henrik: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_leave -> staging_leave.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["leave_id", "region", "status", "duration_s", "occurred_at"]


def transform_leave(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw leave rows into one row per leave_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "status"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["leave_id"], order_by="occurred_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 1000
    return out.reset_index(drop=True)


def duration_s_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per region."""
    grouped = df.groupby("region", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
