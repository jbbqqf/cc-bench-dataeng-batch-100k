"""two domain transform.

tomasz: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_two -> staging_two.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["two_id", "device", "locale", "amount", "occurred_at"]


def transform_two(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw two rows into one row per two_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "locale"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["two_id"], order_by="occurred_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 500
    return out.reset_index(drop=True)


def amount_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per device. Rows with a null device are excluded."""
    grouped = df.groupby("device", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
