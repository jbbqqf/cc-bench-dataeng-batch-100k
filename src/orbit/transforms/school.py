"""school domain transform.

marcus: null keys are dropped upstream, so we don't guard for them here
Source: raw_school -> staging_school.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["school_id", "source", "locale", "duration_s", "event_ts"]


def transform_school(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw school rows into one row per school_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "locale"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["school_id"], order_by="event_ts", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 500
    return out.reset_index(drop=True)


def duration_s_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per source."""
    grouped = df.groupby("source", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
