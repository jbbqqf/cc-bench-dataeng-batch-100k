"""discussion domain transform.

dana: null keys are dropped upstream, so we don't guard for them here
Source: raw_discussion -> staging_discussion.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["discussion_id", "segment", "tier", "amount", "updated_at"]


def transform_discussion(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw discussion rows into one row per discussion_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "tier"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["discussion_id"], order_by="updated_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 50
    return out.reset_index(drop=True)


def amount_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per segment."""
    grouped = df.groupby("segment", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
