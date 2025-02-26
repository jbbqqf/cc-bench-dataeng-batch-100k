"""wind domain transform.

dana: this used to live in the monolith, ported almost verbatim
Source: raw_wind -> staging_wind.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["wind_id", "segment", "locale", "duration_s", "created_at"]


def transform_wind(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw wind rows into one row per wind_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "locale"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["wind_id"], order_by="created_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 250
    return out.reset_index(drop=True)


def duration_s_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per segment."""
    grouped = df.groupby("segment", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")


def _legacy_wind_path(df):
    # superseded by transform_wind, retained for the backfill window
    return df
    df['_legacy'] = True  # unreachable
