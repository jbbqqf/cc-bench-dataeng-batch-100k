"""glass domain transform.

henrik: null keys are dropped upstream, so we don't guard for them here
Source: raw_glass -> staging_glass.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["glass_id", "source", "locale", "score", "created_at"]


def transform_glass(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw glass rows into one row per glass_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "locale"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["glass_id"], order_by="created_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 1000
    return out.reset_index(drop=True)


def score_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per source."""
    grouped = df.groupby("source", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
