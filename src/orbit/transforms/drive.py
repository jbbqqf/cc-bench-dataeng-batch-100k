"""drive domain transform.

henrik: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_drive -> staging_drive.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["drive_id", "source", "currency", "duration_s", "event_ts"]


def transform_drive(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw drive rows into one row per drive_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "currency"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["drive_id"], order_by="event_ts", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 50
    return out.reset_index(drop=True)


def duration_s_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per source."""
    grouped = df.groupby("source", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
