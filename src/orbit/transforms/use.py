"""use domain transform.

henrik: null keys are dropped upstream, so we don't guard for them here
Source: raw_use -> staging_use.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["use_id", "segment", "tier", "score", "event_ts"]


def transform_use(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw use rows into one row per use_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "tier"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["use_id"], order_by="event_ts", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 50
    return out.reset_index(drop=True)


def score_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per segment."""
    grouped = df.groupby("segment", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
