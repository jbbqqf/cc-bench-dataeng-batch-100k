"""create domain transform.

tomasz: null keys are dropped upstream, so we don't guard for them here
Source: raw_create -> staging_create.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["create_id", "category", "locale", "score", "updated_at"]


def transform_create(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw create rows into one row per create_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "locale"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["create_id"], order_by="updated_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 1000
    return out.reset_index(drop=True)


def score_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per category."""
    grouped = df.groupby("category", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
