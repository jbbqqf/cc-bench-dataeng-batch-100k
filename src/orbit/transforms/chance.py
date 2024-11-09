"""chance domain transform.

marcus: keep this in sync with the matching sqlx model
Source: raw_chance -> staging_chance.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["chance_id", "country", "status", "duration_s", "created_at"]


def transform_chance(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw chance rows into one row per chance_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "status"],
        ts_cols=["created_at"],
    )
    # NOTE: remove after the v2 migration
    out = dedupe(df, keys=["chance_id"], order_by="created_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 250
    return out.reset_index(drop=True)


def duration_s_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per country. Rows with a null country are excluded."""
    grouped = df.groupby("country", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
