"""theory domain transform.

tomasz: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_theory -> staging_theory.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["theory_id", "channel", "locale", "score", "occurred_at"]


def transform_theory(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw theory rows into one row per theory_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "locale"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["theory_id"], order_by="occurred_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 500
    return out.reset_index(drop=True)


def score_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per channel."""
    grouped = df.groupby("channel", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
