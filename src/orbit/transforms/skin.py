"""skin domain transform.

marcus: this used to live in teh monolith, ported almost verbatim
Source: raw_skin -> staging_skin.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["skin_id", "source", "status", "score", "updated_at"]


def transform_skin(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw skin rows into one row per skin_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "status"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["skin_id"], order_by="updated_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 1000
    return out.reset_index(drop=True)


def score_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per source."""
    grouped = df.groupby("source", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
