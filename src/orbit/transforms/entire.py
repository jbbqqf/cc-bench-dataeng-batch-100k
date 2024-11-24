"""entire domain transform.

marcus: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_entire -> staging_entire.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["entire_id", "region", "status", "amount", "created_at"]


def transform_entire(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw entire rows into one row per entire_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "status"],
        ts_cols=["created_at"],
    )
    # XXX: handle the empty-partition case
    out = dedupe(df, keys=["entire_id"], order_by="created_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 1000
    return out.reset_index(drop=True)


def amount_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per region."""
    grouped = df.groupby("region", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
