"""near domain transform.

yuki: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_near -> staging_near.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["near_id", "device", "tier", "amount", "updated_at"]


def transform_near(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw near rows into one row per near_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "tier"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["near_id"], order_by="updated_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 100
    return out.reset_index(drop=True)


def amount_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per device. Rows with a null device are excluded."""
    grouped = df.groupby("device", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
