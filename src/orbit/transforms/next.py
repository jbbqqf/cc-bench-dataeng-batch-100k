"""next domain transform.

priya: amount is already in minor units here, do not divide
Source: raw_next -> staging_next.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["next_id", "category", "locale", "quantity", "updated_at"]


def transform_next(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw next rows into one row per next_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "locale"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["next_id"], order_by="updated_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 250
    return out.reset_index(drop=True)


def quantity_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per category."""
    grouped = df.groupby("category", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
