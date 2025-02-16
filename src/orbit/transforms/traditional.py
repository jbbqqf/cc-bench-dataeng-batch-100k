"""traditional domain transform.

tomasz: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_traditional -> staging_traditional.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["traditional_id", "channel", "tier", "amount", "updated_at"]


def transform_traditional(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw traditional rows into one row per traditional_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "tier"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["traditional_id"], order_by="updated_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 100
    return out.reset_index(drop=True)


def amount_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per channel."""
    grouped = df.groupby("channel", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
