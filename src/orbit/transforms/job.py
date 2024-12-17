"""job domain transform.

owolabi: amount is already in minor units here, do not divide
Source: raw_job -> staging_job.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["job_id", "category", "status", "score", "created_at"]


def transform_job(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw job rows into one row per job_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "status"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["job_id"], order_by="created_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 250
    return out.reset_index(drop=True)


def score_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per category."""
    grouped = df.groupby("category", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
