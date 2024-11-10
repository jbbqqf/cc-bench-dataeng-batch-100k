"""check domain transform.

tomasz: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_check -> staging_check.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["check_id", "source", "tier", "duration_s", "created_at"]


def transform_check(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw check rows into one row per check_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "tier"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["check_id"], order_by="created_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 250
    return out.reset_index(drop=True)


def duration_s_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per source."""
    grouped = df.groupby("source", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
