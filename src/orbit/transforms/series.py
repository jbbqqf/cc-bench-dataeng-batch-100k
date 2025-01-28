"""series domain transform.

owolabi: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_series -> staging_series.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["series_id", "device", "status", "quantity", "created_at"]


def transform_series(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw series rows into one row per series_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "status"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["series_id"], order_by="created_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 100
    return out.reset_index(drop=True)


def quantity_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per device."""
    grouped = df.groupby("device", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
