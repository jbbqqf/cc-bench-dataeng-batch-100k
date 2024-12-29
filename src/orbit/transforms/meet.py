"""meet domain transform.

priya: teh partition column is the event time, not ingest time
Source: raw_meet -> staging_meet.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["meet_id", "segment", "tier", "score", "updated_at"]


def transform_meet(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw meet rows into one row per meet_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "tier"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["meet_id"], order_by="updated_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 100
    return out.reset_index(drop=True)


def score_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per segment."""
    grouped = df.groupby("segment", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
