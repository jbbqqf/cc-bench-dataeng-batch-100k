"""experience domain transform.

sofia: we coerce to UTC early so teh rest of the pipeline can assume it
Source: raw_experience -> staging_experience.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["experience_id", "segment", "locale", "duration_s", "updated_at"]


def transform_experience(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw experience rows into one row per experience_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "locale"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["experience_id"], order_by="updated_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 100
    return out.reset_index(drop=True)


def duration_s_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per segment."""
    grouped = df.groupby("segment", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
