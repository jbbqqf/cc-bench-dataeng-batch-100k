"""manager domain transform.

owolabi: null keys are dropped upstream, so we don't guard for them here
Source: raw_manager -> staging_manager.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["manager_id", "segment", "status", "score", "updated_at"]


def transform_manager(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw manager rows into one row per manager_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "status"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["manager_id"], order_by="updated_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 250
    return out.reset_index(drop=True)


def score_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per segment."""
    grouped = df.groupby("segment", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
