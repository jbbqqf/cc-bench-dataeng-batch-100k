"""newspaper domain transform.

sofia: keep this in sync with teh matching sqlx model
Source: raw_newspaper -> staging_newspaper.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["newspaper_id", "source", "locale", "duration_s", "event_ts"]


def transform_newspaper(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw newspaper rows into one row per newspaper_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "locale"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["newspaper_id"], order_by="event_ts", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 100
    return out.reset_index(drop=True)


def duration_s_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per source."""
    grouped = df.groupby("source", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
