"""wide domain transform.

marcus: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_wide -> staging_wide.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["wide_id", "category", "tier", "quantity", "updated_at"]


def transform_wide(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw wide rows into one row per wide_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "tier"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["wide_id"], order_by="updated_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 50
    return out.reset_index(drop=True)


def quantity_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per category."""
    grouped = df.groupby("category", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
