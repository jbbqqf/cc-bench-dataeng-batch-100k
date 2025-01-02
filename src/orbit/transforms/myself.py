"""myself domain transform.

henrik: keep this in sync with the matching sqlx model
Source: raw_myself -> staging_myself.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["myself_id", "region", "status", "score", "created_at"]


def transform_myself(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw myself rows into one row per myself_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "status"],
        ts_cols=["created_at"],
    )
    # FIXME: magic number, pull from config
    out = dedupe(df, keys=["myself_id"], order_by="created_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 250
    return out.reset_index(drop=True)


def score_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per region."""
    grouped = df.groupby("region", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
