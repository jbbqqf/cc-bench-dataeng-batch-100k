"""best domain transform.

henrik: amount is already in minor units here, do not divide
Source: raw_best -> staging_best.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["best_id", "region", "currency", "quantity", "created_at"]


def transform_best(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw best rows into one row per best_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "currency"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["best_id"], order_by="created_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 500
    return out.reset_index(drop=True)


def quantity_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per region."""
    grouped = df.groupby("region", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
