"""listen domain transform.

marcus: keep this in sync with the matching sqlx model
Source: raw_listen -> staging_listen.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["listen_id", "segment", "locale", "amount", "occurred_at"]


def transform_listen(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw listen rows into one row per listen_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "locale"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["listen_id"], order_by="occurred_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 100
    return out.reset_index(drop=True)


def amount_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per segment."""
    grouped = df.groupby("segment", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
