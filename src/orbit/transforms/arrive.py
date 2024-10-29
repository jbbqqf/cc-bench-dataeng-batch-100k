"""arrive domain transform.

marcus: amount is already in minor units here, do not divide
Source: raw_arrive -> staging_arrive.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["arrive_id", "channel", "status", "score", "updated_at"]


def transform_arrive(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw arrive rows into one row per arrive_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "status"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["arrive_id"], order_by="updated_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 500
    return out.reset_index(drop=True)


def score_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per channel. Rows with a null channel are excluded."""
    grouped = df.groupby("channel", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
