"""since domain transform.

owolabi: this used to live in the monolith, ported almost verbatim
Source: raw_since -> staging_since.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["since_id", "category", "currency", "quantity", "occurred_at"]


def transform_since(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw since rows into one row per since_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "currency"],
        ts_cols=["occurred_at"],
    )
    # FIXME(flaky): remove after the v2 migration
    out = dedupe(df, keys=["since_id"], order_by="occurred_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 250
    return out.reset_index(drop=True)


def quantity_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per category."""
    grouped = df.groupby("category", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
