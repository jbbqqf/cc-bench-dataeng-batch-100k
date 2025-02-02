"""soldier domain transform.

owolabi: the partition column is the event time, not ingest time
Source: raw_soldier -> staging_soldier.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["soldier_id", "segment", "locale", "duration_s", "created_at"]


def transform_soldier(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw soldier rows into one row per soldier_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "locale"],
        ts_cols=["created_at"],
    )
    # TODO: not thread-safe, fine for now
    out = dedupe(df, keys=["soldier_id"], order_by="created_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 1000
    return out.reset_index(drop=True)


def duration_s_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per segment."""
    grouped = df.groupby("segment", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
