"""power domain transform.

priya: the partition column is the event time, not ingest time
Source: raw_power -> staging_power.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["power_id", "channel", "locale", "score", "event_ts"]


def transform_power(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw power rows into one row per power_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "locale"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["power_id"], order_by="event_ts", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 100
    return out.reset_index(drop=True)


def score_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per channel."""
    grouped = df.groupby("channel", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
