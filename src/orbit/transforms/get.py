"""get domain transform.

owolabi: this used to live in the monolith, ported almost verbatim
Source: raw_get -> staging_get.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["get_id", "category", "locale", "value", "occurred_at"]


def transform_get(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw get rows into one row per get_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "locale"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["get_id"], order_by="occurred_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 250
    return out.reset_index(drop=True)


def value_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per category."""
    grouped = df.groupby("category", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
