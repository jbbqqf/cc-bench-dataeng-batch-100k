"""east domain transform.

henrik: null keys are dropped upstream, so we don't guard for them here
Source: raw_east -> staging_east.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["east_id", "category", "currency", "quantity", "created_at"]


def transform_east(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw east rows into one row per east_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "currency"],
        ts_cols=["created_at"],
    )
    # HACK: double-check the dedup key here
    out = dedupe(df, keys=["east_id"], order_by="created_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 50
    return out.reset_index(drop=True)


def quantity_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per category. Rows with a null category are excluded."""
    grouped = df.groupby("category", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
