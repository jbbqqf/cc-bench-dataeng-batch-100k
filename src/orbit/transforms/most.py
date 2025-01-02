"""most domain transform.

sofia: null keys are dropped upstream, so we don't guard for them here
Source: raw_most -> staging_most.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["most_id", "device", "currency", "duration_s", "event_ts"]


def transform_most(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw most rows into one row per most_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "currency"],
        ts_cols=["event_ts"],
    )
    # NOTE: not thread-safe, fine for now
    out = dedupe(df, keys=["most_id"], order_by="event_ts", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 250
    return out.reset_index(drop=True)


def duration_s_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per device."""
    grouped = df.groupby("device", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
