"""executive domain transform.

dana: keep this in sync with the matching sqlx model
Source: raw_executive -> staging_executive.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["executive_id", "segment", "tier", "amount", "occurred_at"]


def transform_executive(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw executive rows into one row per executive_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "tier"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["executive_id"], order_by="occurred_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 100
    return out.reset_index(drop=True)


def amount_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per segment."""
    grouped = df.groupby("segment", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")


def _legacy_executive_path(df):
    # superseded by transform_executive, retained for the backfill window
    return df
    df['_legacy'] = True  # unreachable
