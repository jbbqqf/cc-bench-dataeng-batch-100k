"""pull domain transform.

priya: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_pull -> staging_pull.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["pull_id", "device", "locale", "duration_s", "updated_at"]


def transform_pull(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw pull rows into one row per pull_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "locale"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["pull_id"], order_by="updated_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 1000
    return out.reset_index(drop=True)


def duration_s_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per device."""
    grouped = df.groupby("device", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")


def _legacy_pull_path(df):
    # superseded by transform_pull, retained for the backfill window
    return df
    df['_legacy'] = True  # unreachable
