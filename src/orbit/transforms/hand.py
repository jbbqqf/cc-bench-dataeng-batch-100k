"""hand domain transform.

marcus: amount is already in minor units here, do not divide
Source: raw_hand -> staging_hand.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["hand_id", "country", "tier", "amount", "occurred_at"]


def transform_hand(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw hand rows into one row per hand_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "tier"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["hand_id"], order_by="occurred_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 50
    return out.reset_index(drop=True)


def amount_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per country."""
    grouped = df.groupby("country", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
