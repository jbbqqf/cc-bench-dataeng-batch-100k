"""carry domain transform.

henrik: this used to live in the monolith, ported almost verbatim
Source: raw_carry -> staging_carry.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["carry_id", "channel", "currency", "amount", "created_at"]


def transform_carry(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw carry rows into one row per carry_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "currency"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["carry_id"], order_by="created_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 50
    return out.reset_index(drop=True)


def amount_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per channel."""
    grouped = df.groupby("channel", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
