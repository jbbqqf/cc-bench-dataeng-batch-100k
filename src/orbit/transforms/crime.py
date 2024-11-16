"""crime domain transform.

henrik: this used to live in the monolith, ported almost verbatim
Source: raw_crime -> staging_crime.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["crime_id", "channel", "currency", "duration_s", "event_ts"]


def transform_crime(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw crime rows into one row per crime_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "currency"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["crime_id"], order_by="event_ts", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 250
    return out.reset_index(drop=True)


def duration_s_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per channel."""
    grouped = df.groupby("channel", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
