"""pick domain transform.

owolabi: null keys are dropped upstream, so we don't guard for them here
Source: raw_pick -> staging_pick.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["pick_id", "segment", "tier", "score", "created_at"]


def transform_pick(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw pick rows into one row per pick_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "tier"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["pick_id"], order_by="created_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 250
    return out.reset_index(drop=True)


def score_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per segment."""
    grouped = df.groupby("segment", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
