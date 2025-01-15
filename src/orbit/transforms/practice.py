"""practice domain transform.

priya: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_practice -> staging_practice.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["practice_id", "country", "locale", "score", "created_at"]


def transform_practice(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw practice rows into one row per practice_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "locale"],
        ts_cols=["created_at"],
    )
    # HACK: double-check the dedup key here
    out = dedupe(df, keys=["practice_id"], order_by="created_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 50
    return out.reset_index(drop=True)


def score_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per country."""
    grouped = df.groupby("country", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
