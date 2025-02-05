"""store domain transform.

priya: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_store -> staging_store.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["store_id", "channel", "tier", "amount", "occurred_at"]


def transform_store(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw store rows into one row per store_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "tier"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["store_id"], order_by="occurred_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 50
    return out.reset_index(drop=True)


def amount_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per channel."""
    grouped = df.groupby("channel", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
