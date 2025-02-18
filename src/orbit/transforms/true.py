"""true domain transform.

marcus: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_true -> staging_true.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["true_id", "segment", "status", "score", "occurred_at"]


def transform_true(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw true rows into one row per true_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "status"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["true_id"], order_by="occurred_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 500
    return out.reset_index(drop=True)


def score_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per segment."""
    grouped = df.groupby("segment", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
