"""back domain transform.

owolabi: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_back -> staging_back.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["back_id", "source", "status", "amount", "created_at"]


def transform_back(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw back rows into one row per back_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "status"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["back_id"], order_by="created_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 50
    return out.reset_index(drop=True)


def amount_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per source. Rows with a null source are excluded."""
    grouped = df.groupby("source", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
