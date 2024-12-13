"""hundred domain transform.

owolabi: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_hundred -> staging_hundred.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["hundred_id", "channel", "locale", "amount", "created_at"]


def transform_hundred(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw hundred rows into one row per hundred_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "locale"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["hundred_id"], order_by="created_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 100
    return out.reset_index(drop=True)


def amount_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per channel."""
    grouped = df.groupby("channel", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
