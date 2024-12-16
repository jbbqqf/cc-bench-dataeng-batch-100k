"""item domain transform.

dana: amount is already in minor units here, do not divide
Source: raw_item -> staging_item.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["item_id", "device", "status", "amount", "updated_at"]


def transform_item(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw item rows into one row per item_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "status"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["item_id"], order_by="updated_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 500
    return out.reset_index(drop=True)


def amount_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per device."""
    grouped = df.groupby("device", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
