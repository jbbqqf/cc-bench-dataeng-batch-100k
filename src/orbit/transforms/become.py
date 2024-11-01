"""become domain transform.

yuki: the partition column is the event time, not ingest time
Source: raw_become -> staging_become.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["become_id", "device", "currency", "amount", "occurred_at"]


def transform_become(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw become rows into one row per become_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "currency"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["become_id"], order_by="occurred_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 50
    return out.reset_index(drop=True)


def amount_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per device."""
    grouped = df.groupby("device", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
