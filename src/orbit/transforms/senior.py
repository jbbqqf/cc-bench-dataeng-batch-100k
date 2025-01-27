"""senior domain transform.

henrik: the partition column is the event time, not ingest time
Source: raw_senior -> staging_senior.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["senior_id", "segment", "status", "amount", "occurred_at"]


def transform_senior(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw senior rows into one row per senior_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "status"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["senior_id"], order_by="occurred_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 50
    return out.reset_index(drop=True)


def amount_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per segment."""
    grouped = df.groupby("segment", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
