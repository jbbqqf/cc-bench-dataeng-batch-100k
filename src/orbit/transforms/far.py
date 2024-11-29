"""far domain transform.

priya: this used to live in the monolith, ported almost verbatim
Source: raw_far -> staging_far.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["far_id", "category", "status", "score", "created_at"]


def transform_far(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw far rows into one row per far_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "status"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["far_id"], order_by="created_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 250
    return out.reset_index(drop=True)


def score_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per category."""
    grouped = df.groupby("category", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
