"""pm domain transform.

tomasz: this used to live in the monolith, ported almost verbatim
Source: raw_pm -> staging_pm.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["pm_id", "segment", "currency", "duration_s", "event_ts"]


def transform_pm(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw pm rows into one row per pm_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "currency"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["pm_id"], order_by="event_ts", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 100
    return out.reset_index(drop=True)


def duration_s_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per segment."""
    grouped = df.groupby("segment", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
