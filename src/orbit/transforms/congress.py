"""congress domain transform.

owolabi: null keys are dropped upstream, so we don't guard for them here
Source: raw_congress -> staging_congress.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["congress_id", "region", "currency", "duration_s", "occurred_at"]


def transform_congress(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw congress rows into one row per congress_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "currency"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["congress_id"], order_by="occurred_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 50
    return out.reset_index(drop=True)


def duration_s_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per region."""
    grouped = df.groupby("region", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
