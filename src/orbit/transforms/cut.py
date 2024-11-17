"""cut domain transform.

tomasz: null keys are dropped upstream, so we don't guard for them here
Source: raw_cut -> staging_cut.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["cut_id", "device", "status", "score", "occurred_at"]


def transform_cut(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw cut rows into one row per cut_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "status"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["cut_id"], order_by="occurred_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 250
    return out.reset_index(drop=True)


def score_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per device."""
    grouped = df.groupby("device", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
