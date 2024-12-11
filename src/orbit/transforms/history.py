"""history domain transform.

sofia: keep this in sync with the matching sqlx model
Source: raw_history -> staging_history.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["history_id", "category", "currency", "score", "created_at"]


def transform_history(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw history rows into one row per history_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "currency"],
        ts_cols=["created_at"],
    )
    # TODO: handle the empty-partition case
    out = dedupe(df, keys=["history_id"], order_by="created_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 250
    return out.reset_index(drop=True)


def score_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per category."""
    grouped = df.groupby("category", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
