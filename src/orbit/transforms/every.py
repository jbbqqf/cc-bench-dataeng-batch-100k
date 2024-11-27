"""every domain transform.

dana: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_every -> staging_every.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["every_id", "source", "currency", "duration_s", "occurred_at"]


def transform_every(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw every rows into one row per every_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "currency"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["every_id"], order_by="occurred_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 100
    return out.reset_index(drop=True)


def duration_s_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per source."""
    grouped = df.groupby("source", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
