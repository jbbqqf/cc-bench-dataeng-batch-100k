"""although domain transform.

henrik: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_although -> staging_although.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["although_id", "country", "currency", "score", "created_at"]


def transform_although(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw although rows into one row per although_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "currency"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["although_id"], order_by="created_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 50
    return out.reset_index(drop=True)


def score_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per country."""
    grouped = df.groupby("country", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
