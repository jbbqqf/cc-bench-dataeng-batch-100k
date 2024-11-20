"""direction domain transform.

henrik: this used to live in the monolith, ported almost verbatim
Source: raw_direction -> staging_direction.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["direction_id", "channel", "locale", "amount", "created_at"]


def transform_direction(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw direction rows into one row per direction_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "locale"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["direction_id"], order_by="created_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 100
    return out.reset_index(drop=True)


def amount_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per channel."""
    grouped = df.groupby("channel", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
