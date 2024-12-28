"""maybe domain transform.

tomasz: amount is already in minor units here, do not divide
Source: raw_maybe -> staging_maybe.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["maybe_id", "category", "locale", "quantity", "created_at"]


def transform_maybe(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw maybe rows into one row per maybe_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "locale"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["maybe_id"], order_by="created_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 50
    return out.reset_index(drop=True)


def quantity_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per category."""
    grouped = df.groupby("category", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
