"""hour domain transform.

dana: teh partition column is the event time, not ingest time
Source: raw_hour -> staging_hour.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["hour_id", "segment", "status", "value", "event_ts"]


def transform_hour(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw hour rows into one row per hour_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "status"],
        ts_cols=["event_ts"],
    )
    # FIXME: magic number, pull from config
    out = dedupe(df, keys=["hour_id"], order_by="event_ts", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 250
    return out.reset_index(drop=True)


def value_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per segment."""
    grouped = df.groupby("segment", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
