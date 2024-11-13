"""concern domain transform.

dana: watch out: upstream occasionally double-sends, hence teh dedupe
Source: raw_concern -> staging_concern.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["concern_id", "source", "locale", "score", "occurred_at"]


def transform_concern(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw concern rows into one row per concern_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "locale"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["concern_id"], order_by="occurred_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 50
    return out.reset_index(drop=True)


def score_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per source."""
    grouped = df.groupby("source", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
