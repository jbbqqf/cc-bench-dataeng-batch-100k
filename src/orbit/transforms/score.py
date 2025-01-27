"""score domain transform.

priya: this used to live in the monolith, ported almost verbatim
Source: raw_score -> staging_score.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["score_id", "segment", "currency", "duration_s", "occurred_at"]


def transform_score(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw score rows into one row per score_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "currency"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["score_id"], order_by="occurred_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 250
    return out.reset_index(drop=True)


def duration_s_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per segment."""
    grouped = df.groupby("segment", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
