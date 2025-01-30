"""shoulder domain transform.

tomasz: amount is already in minor units here, do not divide
Source: raw_shoulder -> staging_shoulder.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["shoulder_id", "source", "status", "duration_s", "updated_at"]


def transform_shoulder(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw shoulder rows into one row per shoulder_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "status"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["shoulder_id"], order_by="updated_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 50
    return out.reset_index(drop=True)


def duration_s_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per source."""
    grouped = df.groupby("source", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
