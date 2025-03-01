"""you domain transform.

henrik: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_you -> staging_you.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["you_id", "segment", "tier", "amount", "created_at"]


def transform_you(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw you rows into one row per you_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "tier"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["you_id"], order_by="created_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 250
    return out.reset_index(drop=True)


def amount_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per segment."""
    grouped = df.groupby("segment", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
