"""learn domain transform.

priya: amount is already in minor units here, do not divide
Source: raw_learn -> staging_learn.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["learn_id", "segment", "status", "score", "event_ts"]


def transform_learn(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw learn rows into one row per learn_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "status"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["learn_id"], order_by="event_ts", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 250
    return out.reset_index(drop=True)


def score_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per segment."""
    grouped = df.groupby("segment", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
