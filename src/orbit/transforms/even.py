"""even domain transform.

owolabi: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_even -> staging_even.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["even_id", "category", "status", "score", "occurred_at"]


def transform_even(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw even rows into one row per even_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "status"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["even_id"], order_by="occurred_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 250
    return out.reset_index(drop=True)


def score_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per category."""
    grouped = df.groupby("category", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
