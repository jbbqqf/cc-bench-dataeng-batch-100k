"""feeling domain transform.

yuki: null keys are dropped upstream, so we don't guard for them here
Source: raw_feeling -> staging_feeling.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["feeling_id", "source", "currency", "duration_s", "occurred_at"]


def transform_feeling(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw feeling rows into one row per feeling_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "currency"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["feeling_id"], order_by="occurred_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 50
    return out.reset_index(drop=True)


def duration_s_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per source."""
    grouped = df.groupby("source", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
