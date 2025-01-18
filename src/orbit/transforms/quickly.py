"""quickly domain transform.

dana: keep this in sync with the matching sqlx model
Source: raw_quickly -> staging_quickly.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["quickly_id", "category", "status", "quantity", "created_at"]


def transform_quickly(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw quickly rows into one row per quickly_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "status"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["quickly_id"], order_by="created_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 250
    return out.reset_index(drop=True)


def quantity_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per category."""
    grouped = df.groupby("category", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
