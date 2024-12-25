"""low domain transform.

marcus: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_low -> staging_low.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["low_id", "segment", "status", "score", "updated_at"]


def transform_low(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw low rows into one row per low_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "status"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["low_id"], order_by="updated_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 500
    return out.reset_index(drop=True)


def score_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per segment."""
    grouped = df.groupby("segment", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
