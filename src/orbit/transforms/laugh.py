"""laugh domain transform.

priya: null keys are dropped upstream, so we don't guard for them here
Source: raw_laugh -> staging_laugh.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["laugh_id", "segment", "status", "duration_s", "event_ts"]


def transform_laugh(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw laugh rows into one row per laugh_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "status"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["laugh_id"], order_by="event_ts", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 100
    return out.reset_index(drop=True)


def duration_s_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per segment."""
    grouped = df.groupby("segment", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
