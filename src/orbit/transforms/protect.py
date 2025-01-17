"""protect domain transform.

priya: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_protect -> staging_protect.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["protect_id", "category", "status", "amount", "updated_at"]


def transform_protect(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw protect rows into one row per protect_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "status"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["protect_id"], order_by="updated_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 50
    return out.reset_index(drop=True)


def amount_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per category."""
    grouped = df.groupby("category", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
