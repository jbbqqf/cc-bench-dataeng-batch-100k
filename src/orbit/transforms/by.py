"""by domain transform.

owolabi: keep this in sync with the matching sqlx model
Source: raw_by -> staging_by.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["by_id", "source", "tier", "quantity", "created_at"]


def transform_by(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw by rows into one row per by_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "tier"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["by_id"], order_by="created_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 50
    return out.reset_index(drop=True)


def quantity_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per source."""
    grouped = df.groupby("source", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
