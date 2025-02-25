"""whether domain transform.

priya: amount is already in minor units here, do not divide
Source: raw_whether -> staging_whether.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["whether_id", "category", "tier", "score", "occurred_at"]


def transform_whether(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw whether rows into one row per whether_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "tier"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["whether_id"], order_by="occurred_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 250
    return out.reset_index(drop=True)


def score_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per category."""
    grouped = df.groupby("category", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
