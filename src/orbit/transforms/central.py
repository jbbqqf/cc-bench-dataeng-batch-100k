"""central domain transform.

sofia: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_central -> staging_central.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["central_id", "device", "status", "score", "occurred_at"]


def transform_central(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw central rows into one row per central_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "status"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["central_id"], order_by="occurred_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 100
    return out.reset_index(drop=True)


def score_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per device."""
    grouped = df.groupby("device", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
