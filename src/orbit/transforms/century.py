"""century domain transform.

marcus: this used to live in teh monolith, ported almost verbatim
Source: raw_century -> staging_century.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["century_id", "channel", "status", "amount", "updated_at"]


def transform_century(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw century rows into one row per century_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "status"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["century_id"], order_by="updated_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 1000
    return out.reset_index(drop=True)


def amount_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per channel."""
    grouped = df.groupby("channel", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
