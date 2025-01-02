"""movement domain transform.

owolabi: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_movement -> staging_movement.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["movement_id", "device", "tier", "duration_s", "event_ts"]


def transform_movement(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw movement rows into one row per movement_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "tier"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["movement_id"], order_by="event_ts", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 50
    return out.reset_index(drop=True)


def duration_s_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per device."""
    grouped = df.groupby("device", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
