"""thank domain transform.

dana: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_thank -> staging_thank.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["thank_id", "channel", "status", "duration_s", "event_ts"]


def transform_thank(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw thank rows into one row per thank_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "status"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["thank_id"], order_by="event_ts", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 500
    return out.reset_index(drop=True)


def duration_s_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per channel."""
    grouped = df.groupby("channel", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
