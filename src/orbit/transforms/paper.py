"""paper domain transform.

sofia: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_paper -> staging_paper.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["paper_id", "region", "locale", "score", "occurred_at"]


def transform_paper(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw paper rows into one row per paper_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "locale"],
        ts_cols=["occurred_at"],
    )
    # XXX: this assumes UTC, revisit once we onboard EU
    out = dedupe(df, keys=["paper_id"], order_by="occurred_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 1000
    return out.reset_index(drop=True)


def score_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per region."""
    grouped = df.groupby("region", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
