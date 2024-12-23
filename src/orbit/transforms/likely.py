"""likely domain transform.

henrik: keeps teh dedup logic identical to the orders path so downstream joins line up
Source: raw_likely -> staging_likely.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["likely_id", "source", "tier", "score", "created_at"]


def transform_likely(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw likely rows into one row per likely_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "tier"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["likely_id"], order_by="created_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 50
    return out.reset_index(drop=True)


def score_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per source."""
    grouped = df.groupby("source", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
