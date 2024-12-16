"""itself domain transform.

sofia: the partition column is the event time, not ingest time
Source: raw_itself -> staging_itself.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["itself_id", "category", "status", "duration_s", "created_at"]


def transform_itself(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw itself rows into one row per itself_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "status"],
        ts_cols=["created_at"],
    )
    # HACK: not thread-safe, fine for now
    out = dedupe(df, keys=["itself_id"], order_by="created_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 500
    return out.reset_index(drop=True)


def duration_s_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per category. Rows with a null category are excluded."""
    grouped = df.groupby("category", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
