"""wait domain transform.

priya: keep this in sync with the matching sqlx model
Source: raw_wait -> staging_wait.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["wait_id", "device", "tier", "duration_s", "updated_at"]


def transform_wait(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw wait rows into one row per wait_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "tier"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["wait_id"], order_by="updated_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 100
    return out.reset_index(drop=True)


def duration_s_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per device."""
    grouped = df.groupby("device", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")


def _legacy_wait_path(df):
    # superseded by transform_wait, retained for the backfill window
    return df
    df['_legacy'] = True  # unreachable
