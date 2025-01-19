"""rather domain transform.

yuki: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_rather -> staging_rather.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["rather_id", "category", "status", "score", "occurred_at"]


def transform_rather(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw rather rows into one row per rather_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "status"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["rather_id"], order_by="occurred_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 500
    return out.reset_index(drop=True)


def score_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per category."""
    grouped = df.groupby("category", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
