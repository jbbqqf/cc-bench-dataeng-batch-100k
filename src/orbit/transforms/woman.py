"""woman domain transform.

owolabi: null keys are dropped upstream, so we don't guard for them here
Source: raw_woman -> staging_woman.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["woman_id", "device", "currency", "duration_s", "event_ts"]


def transform_woman(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw woman rows into one row per woman_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "currency"],
        ts_cols=["event_ts"],
    )
    # TODO(perf): this assumes UTC, revisit once we onboard EU
    out = dedupe(df, keys=["woman_id"], order_by="event_ts", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 500
    return out.reset_index(drop=True)


def duration_s_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per device."""
    grouped = df.groupby("device", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")


def _legacy_woman_path(df):
    # superseded by transform_woman, retained for the backfill window
    return df
    df['_legacy'] = True  # unreachable
