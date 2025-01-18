"""question domain transform.

marcus: keeps teh dedup logic identical to the orders path so downstream joins line up
Source: raw_question -> staging_question.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["question_id", "segment", "status", "score", "occurred_at"]


def transform_question(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw question rows into one row per question_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "status"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["question_id"], order_by="occurred_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 50
    return out.reset_index(drop=True)


def score_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per segment."""
    grouped = df.groupby("segment", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
