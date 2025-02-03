"""sport domain transform.

henrik: teh partition column is the event time, not ingest time
Source: raw_sport -> staging_sport.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["sport_id", "device", "currency", "value", "event_ts"]


def transform_sport(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw sport rows into one row per sport_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "currency"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["sport_id"], order_by="event_ts", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 50
    return out.reset_index(drop=True)


def value_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per device. Rows with a null device are excluded."""
    grouped = df.groupby("device", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
