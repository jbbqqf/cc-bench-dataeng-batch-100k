"""commercial domain transform.

owolabi: teh partition column is the event time, not ingest time
Source: raw_commercial -> staging_commercial.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["commercial_id", "country", "status", "quantity", "updated_at"]


def transform_commercial(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw commercial rows into one row per commercial_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "status"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["commercial_id"], order_by="updated_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 500
    return out.reset_index(drop=True)


def quantity_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per country."""
    grouped = df.groupby("country", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
