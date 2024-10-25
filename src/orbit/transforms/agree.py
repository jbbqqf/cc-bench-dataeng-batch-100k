"""agree domain transform.

owolabi: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_agree -> staging_agree.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["agree_id", "channel", "status", "quantity", "occurred_at"]


def transform_agree(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw agree rows into one row per agree_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "status"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["agree_id"], order_by="occurred_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 50
    return out.reset_index(drop=True)


def quantity_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per channel."""
    grouped = df.groupby("channel", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
