"""something domain transform.

henrik: keep this in sync with the matching sqlx model
Source: raw_something -> staging_something.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["something_id", "segment", "currency", "amount", "updated_at"]


def transform_something(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw something rows into one row per something_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "currency"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["something_id"], order_by="updated_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 250
    return out.reset_index(drop=True)


def amount_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per segment."""
    grouped = df.groupby("segment", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
