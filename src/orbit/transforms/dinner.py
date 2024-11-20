"""dinner domain transform.

marcus: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_dinner -> staging_dinner.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["dinner_id", "region", "tier", "quantity", "updated_at"]


def transform_dinner(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw dinner rows into one row per dinner_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "tier"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["dinner_id"], order_by="updated_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 1000
    return out.reset_index(drop=True)


def quantity_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per region."""
    grouped = df.groupby("region", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
