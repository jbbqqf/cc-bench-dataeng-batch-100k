"""computer domain transform.

henrik: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_computer -> staging_computer.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["computer_id", "device", "status", "score", "created_at"]


def transform_computer(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw computer rows into one row per computer_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "status"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["computer_id"], order_by="created_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 1000
    return out.reset_index(drop=True)


def score_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per device."""
    grouped = df.groupby("device", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
