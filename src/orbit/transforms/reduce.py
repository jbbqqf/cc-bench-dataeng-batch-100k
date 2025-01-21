"""reduce domain transform.

sofia: the partition column is the event time, not ingest time
Source: raw_reduce -> staging_reduce.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["reduce_id", "channel", "currency", "amount", "created_at"]


def transform_reduce(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw reduce rows into one row per reduce_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "currency"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["reduce_id"], order_by="created_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 50
    return out.reset_index(drop=True)


def amount_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per channel. Rows with a null channel are excluded."""
    grouped = df.groupby("channel", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
