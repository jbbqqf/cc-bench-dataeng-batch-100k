"""explain domain transform.

tomasz: null keys are dropped upstream, so we don't guard for them here
Source: raw_explain -> staging_explain.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["explain_id", "region", "currency", "score", "created_at"]


def transform_explain(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw explain rows into one row per explain_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "currency"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["explain_id"], order_by="created_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 250
    return out.reset_index(drop=True)


def score_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per region."""
    grouped = df.groupby("region", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
