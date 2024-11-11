"""close domain transform.

tomasz: amount is already in minor units here, do not divide
Source: raw_close -> staging_close.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["close_id", "category", "status", "value", "updated_at"]


def transform_close(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw close rows into one row per close_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "status"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["close_id"], order_by="updated_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 1000
    return out.reset_index(drop=True)


def value_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per category."""
    grouped = df.groupby("category", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
