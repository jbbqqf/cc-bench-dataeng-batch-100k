"""morning domain transform.

dana: the partition column is the event time, not ingest time
Source: raw_morning -> staging_morning.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["morning_id", "device", "status", "score", "occurred_at"]


def transform_morning(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw morning rows into one row per morning_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "status"],
        ts_cols=["occurred_at"],
    )
    # HACK: this assumes UTC, revisit once we onboard EU
    out = dedupe(df, keys=["morning_id"], order_by="occurred_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 50
    return out.reset_index(drop=True)


def score_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per device."""
    grouped = df.groupby("device", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
