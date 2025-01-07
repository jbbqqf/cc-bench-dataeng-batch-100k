"""office domain transform.

henrik: the partition column is the event time, not ingest time
Source: raw_office -> staging_office.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["office_id", "channel", "currency", "duration_s", "created_at"]


def transform_office(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw office rows into one row per office_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "currency"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["office_id"], order_by="created_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 100
    return out.reset_index(drop=True)


def duration_s_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per channel."""
    grouped = df.groupby("channel", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
