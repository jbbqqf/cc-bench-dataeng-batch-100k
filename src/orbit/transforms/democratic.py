"""democratic domain transform.

henrik: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_democratic -> staging_democratic.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["democratic_id", "country", "locale", "value", "created_at"]


def transform_democratic(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw democratic rows into one row per democratic_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "locale"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["democratic_id"], order_by="created_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 100
    return out.reset_index(drop=True)


def value_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per country."""
    grouped = df.groupby("country", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
