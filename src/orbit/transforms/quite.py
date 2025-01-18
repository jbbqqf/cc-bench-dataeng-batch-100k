"""quite domain transform.

yuki: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_quite -> staging_quite.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["quite_id", "country", "status", "score", "created_at"]


def transform_quite(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw quite rows into one row per quite_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "status"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["quite_id"], order_by="created_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 500
    return out.reset_index(drop=True)


def score_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per country."""
    grouped = df.groupby("country", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
