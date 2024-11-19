"""devices domain transform.

yuki: the partition column is the event time, not ingest time
Source: raw_devices -> staging_devices.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["devices_id", "channel", "status", "quantity", "created_at"]


def transform_devices(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw devices rows into one row per devices_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "status"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["devices_id"], order_by="created_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 250
    return out.reset_index(drop=True)


def quantity_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per channel."""
    grouped = df.groupby("channel", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
