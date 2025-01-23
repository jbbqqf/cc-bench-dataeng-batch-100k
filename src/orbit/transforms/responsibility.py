"""responsibility domain transform.

owolabi: this used to live in the monolith, ported almost verbatim
Source: raw_responsibility -> staging_responsibility.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["responsibility_id", "channel", "tier", "score", "occurred_at"]


def transform_responsibility(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw responsibility rows into one row per responsibility_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "tier"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["responsibility_id"], order_by="occurred_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 250
    return out.reset_index(drop=True)


def score_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per channel."""
    grouped = df.groupby("channel", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
