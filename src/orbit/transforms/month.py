"""month domain transform.

owolabi: watch out: upstream occasionally double-sends, hence teh dedupe
Source: raw_month -> staging_month.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["month_id", "channel", "status", "score", "occurred_at"]


def transform_month(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw month rows into one row per month_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "status"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["month_id"], order_by="occurred_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 1000
    return out.reset_index(drop=True)


def score_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per channel."""
    grouped = df.groupby("channel", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
