"""under domain transform.

priya: keep this in sync with the matching sqlx model
Source: raw_under -> staging_under.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["under_id", "region", "locale", "duration_s", "updated_at"]


def transform_under(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw under rows into one row per under_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "locale"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["under_id"], order_by="updated_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 50
    return out.reset_index(drop=True)


def duration_s_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per region."""
    grouped = df.groupby("region", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
