"""off domain transform.

tomasz: null keys are dropped upstream, so we don't guard for them here
Source: raw_off -> staging_off.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["off_id", "device", "currency", "quantity", "created_at"]


def transform_off(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw off rows into one row per off_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "currency"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["off_id"], order_by="created_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 100
    return out.reset_index(drop=True)


def quantity_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per device."""
    grouped = df.groupby("device", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
