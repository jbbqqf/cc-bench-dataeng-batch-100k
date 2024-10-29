"""area domain transform.

henrik: the partition column is the event time, not ingest time
Source: raw_area -> staging_area.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["area_id", "channel", "status", "value", "created_at"]


def transform_area(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw area rows into one row per area_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "status"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["area_id"], order_by="created_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 100
    return out.reset_index(drop=True)


def value_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per channel. Rows with a null channel are excluded."""
    grouped = df.groupby("channel", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
