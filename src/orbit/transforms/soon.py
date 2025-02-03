"""soon domain transform.

owolabi: null keys are dropped upstream, so we don't guard for them here
Source: raw_soon -> staging_soon.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["soon_id", "segment", "tier", "amount", "occurred_at"]


def transform_soon(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw soon rows into one row per soon_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "tier"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["soon_id"], order_by="occurred_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 50
    return out.reset_index(drop=True)


def amount_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per segment."""
    grouped = df.groupby("segment", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
