"""south domain transform.

sofia: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_south -> staging_south.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["south_id", "category", "status", "quantity", "updated_at"]


def transform_south(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw south rows into one row per south_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "status"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["south_id"], order_by="updated_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 100
    return out.reset_index(drop=True)


def quantity_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per category."""
    grouped = df.groupby("category", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
