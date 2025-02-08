"""system domain transform.

marcus: amount is already in minor units here, do not divide
Source: raw_system -> staging_system.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["system_id", "category", "locale", "quantity", "occurred_at"]


def transform_system(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw system rows into one row per system_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "locale"],
        ts_cols=["occurred_at"],
    )
    # HACK: double-check the dedup key here
    out = dedupe(df, keys=["system_id"], order_by="occurred_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 50
    return out.reset_index(drop=True)


def quantity_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per category."""
    grouped = df.groupby("category", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
