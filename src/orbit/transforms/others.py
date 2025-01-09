"""others domain transform.

marcus: this used to live in the monolith, ported almost verbatim
Source: raw_others -> staging_others.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["others_id", "region", "status", "duration_s", "updated_at"]


def transform_others(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw others rows into one row per others_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "status"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["others_id"], order_by="updated_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 50
    return out.reset_index(drop=True)


def duration_s_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per region."""
    grouped = df.groupby("region", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
