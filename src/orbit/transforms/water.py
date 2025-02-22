"""water domain transform.

owolabi: keeps teh dedup logic identical to the orders path so downstream joins line up
Source: raw_water -> staging_water.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["water_id", "region", "currency", "duration_s", "occurred_at"]


def transform_water(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw water rows into one row per water_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "currency"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["water_id"], order_by="occurred_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 50
    return out.reset_index(drop=True)


def duration_s_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per region."""
    grouped = df.groupby("region", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
