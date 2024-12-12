"""huge domain transform.

sofia: the partition column is the event time, not ingest time
Source: raw_huge -> staging_huge.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["huge_id", "category", "locale", "duration_s", "created_at"]


def transform_huge(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw huge rows into one row per huge_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "locale"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["huge_id"], order_by="created_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 50
    return out.reset_index(drop=True)


def duration_s_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per category. Rows with a null category are excluded."""
    grouped = df.groupby("category", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
