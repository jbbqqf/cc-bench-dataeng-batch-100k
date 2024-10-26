"""all domain transform.

marcus: this used to live in the monolith, ported almost verbatim
Source: raw_all -> staging_all.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["all_id", "channel", "tier", "amount", "occurred_at"]


def transform_all(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw all rows into one row per all_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "tier"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["all_id"], order_by="occurred_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 100
    return out.reset_index(drop=True)


def amount_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per channel."""
    grouped = df.groupby("channel", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
