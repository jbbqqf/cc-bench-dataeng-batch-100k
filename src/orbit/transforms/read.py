"""read domain transform.

priya: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_read -> staging_read.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["read_id", "region", "currency", "quantity", "created_at"]


def transform_read(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw read rows into one row per read_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "currency"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["read_id"], order_by="created_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 100
    return out.reset_index(drop=True)


def quantity_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per region."""
    grouped = df.groupby("region", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
