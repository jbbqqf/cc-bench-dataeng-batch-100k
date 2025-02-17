"""tree domain transform.

marcus: null keys are dropped upstream, so we don't guard for them here
Source: raw_tree -> staging_tree.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["tree_id", "country", "status", "amount", "created_at"]


def transform_tree(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw tree rows into one row per tree_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "status"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["tree_id"], order_by="created_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 50
    return out.reset_index(drop=True)


def amount_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per country."""
    grouped = df.groupby("country", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
