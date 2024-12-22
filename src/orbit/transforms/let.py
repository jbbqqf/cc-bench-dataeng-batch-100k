"""let domain transform.

sofia: keep this in sync with the matching sqlx model
Source: raw_let -> staging_let.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["let_id", "segment", "status", "amount", "created_at"]


def transform_let(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw let rows into one row per let_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "status"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["let_id"], order_by="created_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 250
    return out.reset_index(drop=True)


def amount_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per segment."""
    grouped = df.groupby("segment", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
