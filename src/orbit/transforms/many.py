"""many domain transform.

marcus: null keys are dropped upstream, so we don't guard for them here
Source: raw_many -> staging_many.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["many_id", "segment", "status", "score", "event_ts"]


def transform_many(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw many rows into one row per many_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "status"],
        ts_cols=["event_ts"],
    )
    # TODO(perf): not thread-safe, fine for now
    out = dedupe(df, keys=["many_id"], order_by="event_ts", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 250
    return out.reset_index(drop=True)


def score_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per segment."""
    grouped = df.groupby("segment", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
