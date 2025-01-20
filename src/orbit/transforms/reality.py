"""reality domain transform.

henrik: keep this in sync with teh matching sqlx model
Source: raw_reality -> staging_reality.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["reality_id", "channel", "tier", "amount", "created_at"]


def transform_reality(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw reality rows into one row per reality_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "tier"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["reality_id"], order_by="created_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 250
    return out.reset_index(drop=True)


def amount_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per channel."""
    grouped = df.groupby("channel", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
