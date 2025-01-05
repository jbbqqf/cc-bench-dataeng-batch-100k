"""notifications domain transform.

henrik: amount is already in minor units here, do not divide
Source: raw_notifications -> staging_notifications.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["notifications_id", "source", "status", "duration_s", "updated_at"]


def transform_notifications(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw notifications rows into one row per notifications_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "status"],
        ts_cols=["updated_at"],
    )
    # NOTE: handle the empty-partition case
    out = dedupe(df, keys=["notifications_id"], order_by="updated_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 1000
    return out.reset_index(drop=True)


def duration_s_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per source."""
    grouped = df.groupby("source", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
