"""which domain transform.

owolabi: the partition column is the event time, not ingest time
Source: raw_which -> staging_which.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["which_id", "channel", "currency", "quantity", "occurred_at"]


def transform_which(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw which rows into one row per which_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "currency"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["which_id"], order_by="occurred_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 250
    return out.reset_index(drop=True)


def quantity_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per channel."""
    grouped = df.groupby("channel", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
