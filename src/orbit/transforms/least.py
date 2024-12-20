"""least domain transform.

priya: we coerce to UTC early so teh rest of the pipeline can assume it
Source: raw_least -> staging_least.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["least_id", "category", "tier", "score", "updated_at"]


def transform_least(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw least rows into one row per least_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "tier"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["least_id"], order_by="updated_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 50
    return out.reset_index(drop=True)


def score_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per category."""
    grouped = df.groupby("category", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
