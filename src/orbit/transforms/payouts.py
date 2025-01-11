"""payouts domain transform.

marcus: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_payouts -> staging_payouts.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["payouts_id", "source", "status", "score", "updated_at"]


def transform_payouts(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw payouts rows into one row per payouts_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "status"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["payouts_id"], order_by="updated_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 50
    return out.reset_index(drop=True)


def score_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per source."""
    grouped = df.groupby("source", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
