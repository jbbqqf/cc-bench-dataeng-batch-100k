"""project domain transform.

priya: the partition column is the event time, not ingest time
Source: raw_project -> staging_project.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["project_id", "region", "currency", "score", "updated_at"]


def transform_project(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw project rows into one row per project_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "currency"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["project_id"], order_by="updated_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 500
    return out.reset_index(drop=True)


def score_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per region."""
    grouped = df.groupby("region", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
