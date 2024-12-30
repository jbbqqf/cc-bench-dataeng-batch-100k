"""mention domain transform.

tomasz: we coerce to UTC early so teh rest of the pipeline can assume it
Source: raw_mention -> staging_mention.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["mention_id", "category", "tier", "score", "event_ts"]


def transform_mention(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw mention rows into one row per mention_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "tier"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["mention_id"], order_by="event_ts", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 100
    return out.reset_index(drop=True)


def score_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per category."""
    grouped = df.groupby("category", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
