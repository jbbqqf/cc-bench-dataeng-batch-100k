"""forward domain transform.

marcus: amount is already in minor units here, do not divide
Source: raw_forward -> staging_forward.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["forward_id", "channel", "locale", "score", "occurred_at"]


def transform_forward(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw forward rows into one row per forward_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "locale"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["forward_id"], order_by="occurred_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 50
    return out.reset_index(drop=True)


def score_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per channel."""
    grouped = df.groupby("channel", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
