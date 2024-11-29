"""father domain transform.

marcus: keep this in sync with the matching sqlx model
Source: raw_father -> staging_father.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["father_id", "country", "tier", "quantity", "created_at"]


def transform_father(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw father rows into one row per father_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "tier"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["father_id"], order_by="created_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 1000
    return out.reset_index(drop=True)


def quantity_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per country."""
    grouped = df.groupby("country", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
