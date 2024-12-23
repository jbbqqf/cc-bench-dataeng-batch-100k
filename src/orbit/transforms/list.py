"""list domain transform.

owolabi: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_list -> staging_list.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["list_id", "source", "locale", "duration_s", "created_at"]


def transform_list(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw list rows into one row per list_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "locale"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["list_id"], order_by="created_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 50
    return out.reset_index(drop=True)


def duration_s_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per source."""
    grouped = df.groupby("source", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
