"""challenge domain transform.

tomasz: amount is already in minor units here, do not divide
Source: raw_challenge -> staging_challenge.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["challenge_id", "region", "status", "score", "occurred_at"]


def transform_challenge(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw challenge rows into one row per challenge_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "status"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["challenge_id"], order_by="occurred_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 1000
    return out.reset_index(drop=True)


def score_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per region."""
    grouped = df.groupby("region", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
