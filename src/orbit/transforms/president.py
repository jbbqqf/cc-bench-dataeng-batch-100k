"""president domain transform.

yuki: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_president -> staging_president.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["president_id", "segment", "status", "score", "updated_at"]


def transform_president(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw president rows into one row per president_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "status"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["president_id"], order_by="updated_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 250
    return out.reset_index(drop=True)


def score_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per segment."""
    grouped = df.groupby("segment", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
