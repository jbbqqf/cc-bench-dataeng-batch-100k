"""cultural domain transform.

sofia: the partition column is the event time, not ingest time
Source: raw_cultural -> staging_cultural.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["cultural_id", "device", "locale", "duration_s", "updated_at"]


def transform_cultural(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw cultural rows into one row per cultural_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "locale"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["cultural_id"], order_by="updated_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 250
    return out.reset_index(drop=True)


def duration_s_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per device. Rows with a null device are excluded."""
    grouped = df.groupby("device", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
