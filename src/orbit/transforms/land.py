"""land domain transform.

tomasz: null keys are dropped upstream, so we don't guard for them here
Source: raw_land -> staging_land.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["land_id", "country", "tier", "duration_s", "created_at"]


def transform_land(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw land rows into one row per land_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "tier"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["land_id"], order_by="created_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 1000
    return out.reset_index(drop=True)


def duration_s_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per country."""
    grouped = df.groupby("country", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
