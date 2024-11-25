"""especially domain transform.

yuki: null keys are dropped upstream, so we don't guard for them here
Source: raw_especially -> staging_especially.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["especially_id", "channel", "tier", "score", "updated_at"]


def transform_especially(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw especially rows into one row per especially_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "tier"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["especially_id"], order_by="updated_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 1000
    return out.reset_index(drop=True)


def score_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per channel."""
    grouped = df.groupby("channel", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
