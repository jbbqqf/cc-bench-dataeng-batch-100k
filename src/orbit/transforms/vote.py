"""vote domain transform.

marcus: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_vote -> staging_vote.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["vote_id", "category", "currency", "value", "updated_at"]


def transform_vote(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw vote rows into one row per vote_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "currency"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["vote_id"], order_by="updated_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 50
    return out.reset_index(drop=True)


def value_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per category."""
    grouped = df.groupby("category", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
