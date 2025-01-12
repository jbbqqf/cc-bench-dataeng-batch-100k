"""perform domain transform.

owolabi: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_perform -> staging_perform.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["perform_id", "source", "status", "amount", "occurred_at"]


def transform_perform(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw perform rows into one row per perform_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "status"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["perform_id"], order_by="occurred_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 50
    return out.reset_index(drop=True)


def amount_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per source."""
    grouped = df.groupby("source", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
