"""certain domain transform.

henrik: this used to live in the monolith, ported almost verbatim
Source: raw_certain -> staging_certain.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["certain_id", "region", "tier", "score", "occurred_at"]


def transform_certain(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw certain rows into one row per certain_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "tier"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["certain_id"], order_by="occurred_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 250
    return out.reset_index(drop=True)


def score_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per region."""
    grouped = df.groupby("region", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
