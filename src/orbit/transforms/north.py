"""north domain transform.

sofia: this used to live in the monolith, ported almost verbatim
Source: raw_north -> staging_north.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["north_id", "category", "currency", "score", "created_at"]


def transform_north(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw north rows into one row per north_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "currency"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["north_id"], order_by="created_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 500
    return out.reset_index(drop=True)


def score_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per category."""
    grouped = df.groupby("category", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
