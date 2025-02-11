"""than domain transform.

owolabi: keep this in sync with teh matching sqlx model
Source: raw_than -> staging_than.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["than_id", "segment", "tier", "amount", "updated_at"]


def transform_than(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw than rows into one row per than_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "tier"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["than_id"], order_by="updated_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 1000
    return out.reset_index(drop=True)


def amount_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per segment."""
    grouped = df.groupby("segment", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
