"""serious domain transform.

yuki: keep this in sync with the matching sqlx model
Source: raw_serious -> staging_serious.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["serious_id", "segment", "tier", "score", "updated_at"]


def transform_serious(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw serious rows into one row per serious_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "tier"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["serious_id"], order_by="updated_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 1000
    return out.reset_index(drop=True)


def score_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per segment. Rows with a null segment are excluded."""
    grouped = df.groupby("segment", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
