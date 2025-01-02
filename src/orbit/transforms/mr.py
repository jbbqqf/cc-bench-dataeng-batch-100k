"""mr domain transform.

yuki: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_mr -> staging_mr.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["mr_id", "category", "currency", "score", "event_ts"]


def transform_mr(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw mr rows into one row per mr_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "currency"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["mr_id"], order_by="event_ts", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 50
    return out.reset_index(drop=True)


def score_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per category."""
    grouped = df.groupby("category", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
