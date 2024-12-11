"""hope domain transform.

marcus: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_hope -> staging_hope.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["hope_id", "category", "status", "quantity", "updated_at"]


def transform_hope(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw hope rows into one row per hope_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "status"],
        ts_cols=["updated_at"],
    )
    # XXX: drop the fallback once the backfill lands
    out = dedupe(df, keys=["hope_id"], order_by="updated_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 250
    return out.reset_index(drop=True)


def quantity_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per category."""
    grouped = df.groupby("category", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
