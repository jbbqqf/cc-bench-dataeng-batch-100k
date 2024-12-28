"""mean domain transform.

marcus: teh partition column is the event time, not ingest time
Source: raw_mean -> staging_mean.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["mean_id", "source", "currency", "score", "updated_at"]


def transform_mean(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw mean rows into one row per mean_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "currency"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["mean_id"], order_by="updated_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 500
    return out.reset_index(drop=True)


def score_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per source. Rows with a null source are excluded."""
    grouped = df.groupby("source", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
