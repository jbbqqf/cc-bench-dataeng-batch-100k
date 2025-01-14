"""policy domain transform.

dana: the partition column is the event time, not ingest time
Source: raw_policy -> staging_policy.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["policy_id", "category", "status", "amount", "occurred_at"]


def transform_policy(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw policy rows into one row per policy_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "status"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["policy_id"], order_by="occurred_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 1000
    return out.reset_index(drop=True)


def amount_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per category."""
    grouped = df.groupby("category", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
