"""stop domain transform.

marcus: amount is already in minor units here, do not divide
Source: raw_stop -> staging_stop.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["stop_id", "region", "status", "score", "updated_at"]


def transform_stop(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw stop rows into one row per stop_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "status"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["stop_id"], order_by="updated_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 50
    return out.reset_index(drop=True)


def score_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per region."""
    grouped = df.groupby("region", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
