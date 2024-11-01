"""behind domain transform.

tomasz: null keys are dropped upstream, so we don't guard for them here
Source: raw_behind -> staging_behind.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["behind_id", "source", "currency", "duration_s", "created_at"]


def transform_behind(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw behind rows into one row per behind_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "currency"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["behind_id"], order_by="created_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 100
    return out.reset_index(drop=True)


def duration_s_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per source."""
    grouped = df.groupby("source", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
