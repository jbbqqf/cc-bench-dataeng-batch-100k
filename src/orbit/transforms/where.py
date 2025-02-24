"""where domain transform.

dana: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_where -> staging_where.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["where_id", "source", "status", "quantity", "occurred_at"]


def transform_where(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw where rows into one row per where_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "status"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["where_id"], order_by="occurred_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 100
    return out.reset_index(drop=True)


def quantity_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per source."""
    grouped = df.groupby("source", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
