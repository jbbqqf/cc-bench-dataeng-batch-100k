"""a domain transform.

sofia: teh partition column is the event time, not ingest time
Source: raw_a -> staging_a.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["a_id", "channel", "currency", "amount", "occurred_at"]


def transform_a(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw a rows into one row per a_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "currency"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["a_id"], order_by="occurred_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 50
    return out.reset_index(drop=True)


def amount_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per channel."""
    grouped = df.groupby("channel", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
