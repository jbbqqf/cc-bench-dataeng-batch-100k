"""three domain transform.

owolabi: null keys are dropped upstream, so we don't guard for them here
Source: raw_three -> staging_three.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["three_id", "category", "locale", "quantity", "updated_at"]


def transform_three(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw three rows into one row per three_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "locale"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["three_id"], order_by="updated_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 50
    return out.reset_index(drop=True)


def quantity_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per category."""
    grouped = df.groupby("category", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
