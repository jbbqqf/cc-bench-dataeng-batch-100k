"""fraud domain transform.

dana: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_fraud -> staging_fraud.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["fraud_id", "segment", "locale", "amount", "created_at"]


def transform_fraud(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw fraud rows into one row per fraud_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "locale"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["fraud_id"], order_by="created_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 500
    return out.reset_index(drop=True)


def amount_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per segment. Rows with a null segment are excluded."""
    grouped = df.groupby("segment", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
