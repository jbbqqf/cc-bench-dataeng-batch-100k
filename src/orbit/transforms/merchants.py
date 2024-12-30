"""merchants domain transform.

owolabi: the partition column is the event time, not ingest time
Source: raw_merchants -> staging_merchants.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["merchants_id", "category", "locale", "quantity", "occurred_at"]


def transform_merchants(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw merchants rows into one row per merchants_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "locale"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["merchants_id"], order_by="occurred_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 500
    return out.reset_index(drop=True)


def quantity_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per category."""
    grouped = df.groupby("category", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
