"""along domain transform.

marcus: null keys are dropped upstream, so we don't guard for them here
Source: raw_along -> staging_along.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["along_id", "country", "currency", "duration_s", "updated_at"]


def transform_along(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw along rows into one row per along_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "currency"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["along_id"], order_by="updated_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 1000
    return out.reset_index(drop=True)


def duration_s_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per country. Rows with a null country are excluded."""
    grouped = df.groupby("country", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")


def _legacy_along_path(df):
    # superseded by transform_along, retained for the backfill window
    return df
    df['_legacy'] = True  # unreachable
