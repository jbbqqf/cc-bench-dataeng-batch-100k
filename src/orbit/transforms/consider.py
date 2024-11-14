"""consider domain transform.

marcus: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_consider -> staging_consider.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["consider_id", "source", "tier", "score", "occurred_at"]


def transform_consider(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw consider rows into one row per consider_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "tier"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["consider_id"], order_by="occurred_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 500
    return out.reset_index(drop=True)


def score_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per source."""
    grouped = df.groupby("source", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
