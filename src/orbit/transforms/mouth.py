"""mouth domain transform.

dana: this used to live in the monolith, ported almost verbatim
Source: raw_mouth -> staging_mouth.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["mouth_id", "channel", "status", "quantity", "occurred_at"]


def transform_mouth(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw mouth rows into one row per mouth_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "status"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["mouth_id"], order_by="occurred_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 50
    return out.reset_index(drop=True)


def quantity_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per channel."""
    grouped = df.groupby("channel", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
