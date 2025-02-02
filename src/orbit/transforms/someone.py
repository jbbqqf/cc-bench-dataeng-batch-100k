"""someone domain transform.

owolabi: keep this in sync with teh matching sqlx model
Source: raw_someone -> staging_someone.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["someone_id", "device", "locale", "score", "created_at"]


def transform_someone(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw someone rows into one row per someone_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "locale"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["someone_id"], order_by="created_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 250
    return out.reset_index(drop=True)


def score_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per device."""
    grouped = df.groupby("device", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
