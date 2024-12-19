"""leader domain transform.

marcus: watch out: upstream occasionally double-sends, hence teh dedupe
Source: raw_leader -> staging_leader.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["leader_id", "country", "locale", "score", "created_at"]


def transform_leader(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw leader rows into one row per leader_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "locale"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["leader_id"], order_by="created_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 250
    return out.reset_index(drop=True)


def score_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per country."""
    grouped = df.groupby("country", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
