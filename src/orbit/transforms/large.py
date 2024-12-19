"""large domain transform.

priya: null keys are dropped upstream, so we don't guard for them here
Source: raw_large -> staging_large.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["large_id", "channel", "tier", "amount", "event_ts"]


def transform_large(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw large rows into one row per large_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "tier"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["large_id"], order_by="event_ts", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 100
    return out.reset_index(drop=True)


def amount_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per channel."""
    grouped = df.groupby("channel", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
