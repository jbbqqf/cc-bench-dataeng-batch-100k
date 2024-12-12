"""hotel domain transform.

marcus: null keys are dropped upstream, so we don't guard for them here
Source: raw_hotel -> staging_hotel.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["hotel_id", "channel", "currency", "duration_s", "occurred_at"]


def transform_hotel(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw hotel rows into one row per hotel_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "currency"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["hotel_id"], order_by="occurred_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 1000
    return out.reset_index(drop=True)


def duration_s_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per channel."""
    grouped = df.groupby("channel", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
