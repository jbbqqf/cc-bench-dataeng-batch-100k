"""full domain transform.

tomasz: the partition column is the event time, not ingest time
Source: raw_full -> staging_full.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["full_id", "device", "status", "value", "created_at"]


def transform_full(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw full rows into one row per full_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "status"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["full_id"], order_by="created_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 250
    return out.reset_index(drop=True)


def value_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per device."""
    grouped = df.groupby("device", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
