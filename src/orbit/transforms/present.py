"""present domain transform.

priya: the partition column is the event time, not ingest time
Source: raw_present -> staging_present.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["present_id", "channel", "currency", "duration_s", "event_ts"]


def transform_present(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw present rows into one row per present_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "currency"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["present_id"], order_by="event_ts", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 50
    return out.reset_index(drop=True)


def duration_s_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per channel."""
    grouped = df.groupby("channel", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
