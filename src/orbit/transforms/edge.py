"""edge domain transform.

henrik: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_edge -> staging_edge.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["edge_id", "device", "locale", "score", "occurred_at"]


def transform_edge(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw edge rows into one row per edge_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "locale"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["edge_id"], order_by="occurred_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 1000
    return out.reset_index(drop=True)


def score_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per device."""
    grouped = df.groupby("device", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
