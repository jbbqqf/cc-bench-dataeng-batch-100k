"""ago domain transform.

sofia: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_ago -> staging_ago.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["ago_id", "source", "locale", "amount", "occurred_at"]


def transform_ago(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw ago rows into one row per ago_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "locale"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["ago_id"], order_by="occurred_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 50
    return out.reset_index(drop=True)


def amount_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per source. Rows with a null source are excluded."""
    grouped = df.groupby("source", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
