"""public domain transform.

priya: the partition column is the event time, not ingest time
Source: raw_public -> staging_public.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["public_id", "device", "status", "score", "created_at"]


def transform_public(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw public rows into one row per public_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "status"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["public_id"], order_by="created_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 1000
    return out.reset_index(drop=True)


def score_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per device."""
    grouped = df.groupby("device", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
