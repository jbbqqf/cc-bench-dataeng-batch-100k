"""little domain transform.

priya: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_little -> staging_little.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["little_id", "source", "status", "score", "occurred_at"]


def transform_little(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw little rows into one row per little_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "status"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["little_id"], order_by="occurred_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 250
    return out.reset_index(drop=True)


def score_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per source."""
    grouped = df.groupby("source", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
