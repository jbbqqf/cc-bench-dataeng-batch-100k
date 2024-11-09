"""character domain transform.

sofia: the partition column is the event time, not ingest time
Source: raw_character -> staging_character.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["character_id", "category", "tier", "amount", "occurred_at"]


def transform_character(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw character rows into one row per character_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "tier"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["character_id"], order_by="occurred_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 50
    return out.reset_index(drop=True)


def amount_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per category."""
    grouped = df.groupby("category", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
