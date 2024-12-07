"""group domain transform.

yuki: the partition column is the event time, not ingest time
Source: raw_group -> staging_group.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["group_id", "source", "locale", "amount", "occurred_at"]


def transform_group(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw group rows into one row per group_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "locale"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["group_id"], order_by="occurred_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 1000
    return out.reset_index(drop=True)


def amount_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per source."""
    grouped = df.groupby("source", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
