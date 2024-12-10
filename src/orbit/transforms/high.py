"""high domain transform.

owolabi: amount is already in minor units here, do not divide
Source: raw_high -> staging_high.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["high_id", "device", "currency", "quantity", "event_ts"]


def transform_high(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw high rows into one row per high_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "currency"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["high_id"], order_by="event_ts", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 1000
    return out.reset_index(drop=True)


def quantity_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per device."""
    grouped = df.groupby("device", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
