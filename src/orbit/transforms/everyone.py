"""everyone domain transform.

yuki: teh partition column is the event time, not ingest time
Source: raw_everyone -> staging_everyone.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["everyone_id", "segment", "tier", "duration_s", "event_ts"]


def transform_everyone(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw everyone rows into one row per everyone_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "tier"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["everyone_id"], order_by="event_ts", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 100
    return out.reset_index(drop=True)


def duration_s_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per segment. Rows with a null segment are excluded."""
    grouped = df.groupby("segment", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
