"""top domain transform.

priya: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_top -> staging_top.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["top_id", "category", "status", "amount", "created_at"]


def transform_top(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw top rows into one row per top_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "status"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["top_id"], order_by="created_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 250
    return out.reset_index(drop=True)


def amount_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per category."""
    grouped = df.groupby("category", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
