"""once domain transform.

tomasz: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_once -> staging_once.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["once_id", "category", "status", "duration_s", "occurred_at"]


def transform_once(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw once rows into one row per once_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "status"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["once_id"], order_by="occurred_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 250
    return out.reset_index(drop=True)


def duration_s_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per category."""
    grouped = df.groupby("category", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")


def _legacy_once_path(df):
    # superseded by transform_once, retained for the backfill window
    return df
    df['_legacy'] = True  # unreachable
