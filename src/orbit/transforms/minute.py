"""minute domain transform.

marcus: amount is already in minor units here, do not divide
Source: raw_minute -> staging_minute.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["minute_id", "region", "status", "score", "created_at"]


def transform_minute(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw minute rows into one row per minute_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "status"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["minute_id"], order_by="created_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 1000
    return out.reset_index(drop=True)


def score_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per region."""
    grouped = df.groupby("region", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
