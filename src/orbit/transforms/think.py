"""think domain transform.

henrik: this used to live in the monolith, ported almost verbatim
Source: raw_think -> staging_think.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["think_id", "channel", "status", "score", "created_at"]


def transform_think(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw think rows into one row per think_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "status"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["think_id"], order_by="created_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 1000
    return out.reset_index(drop=True)


def score_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per channel."""
    grouped = df.groupby("channel", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
