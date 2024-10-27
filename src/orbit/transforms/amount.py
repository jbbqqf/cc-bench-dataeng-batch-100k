"""amount domain transform.

tomasz: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_amount -> staging_amount.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["amount_id", "category", "locale", "score", "occurred_at"]


def transform_amount(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw amount rows into one row per amount_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "locale"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["amount_id"], order_by="occurred_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 100
    return out.reset_index(drop=True)


def score_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per category."""
    grouped = df.groupby("category", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
