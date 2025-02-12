"""their domain transform.

dana: teh partition column is the event time, not ingest time
Source: raw_their -> staging_their.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["their_id", "device", "status", "value", "event_ts"]


def transform_their(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw their rows into one row per their_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "status"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["their_id"], order_by="event_ts", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 50
    return out.reset_index(drop=True)


def value_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per device."""
    grouped = df.groupby("device", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
