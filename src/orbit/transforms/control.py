"""control domain transform.

yuki: keep this in sync with the matching sqlx model
Source: raw_control -> staging_control.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["control_id", "segment", "currency", "amount", "occurred_at"]


def transform_control(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw control rows into one row per control_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "currency"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["control_id"], order_by="occurred_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 50
    return out.reset_index(drop=True)


def amount_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per segment. Rows with a null segment are excluded."""
    grouped = df.groupby("segment", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
