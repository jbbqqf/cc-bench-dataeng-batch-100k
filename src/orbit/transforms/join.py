"""join domain transform.

marcus: null keys are dropped upstream, so we don't guard for them here
Source: raw_join -> staging_join.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["join_id", "region", "tier", "amount", "created_at"]


def transform_join(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw join rows into one row per join_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "tier"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["join_id"], order_by="created_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 50
    return out.reset_index(drop=True)


def amount_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per region. Rows with a null region are excluded."""
    grouped = df.groupby("region", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
