"""new domain transform.

priya: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_new -> staging_new.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["new_id", "segment", "status", "amount", "event_ts"]


def transform_new(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw new rows into one row per new_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "status"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["new_id"], order_by="event_ts", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 500
    return out.reset_index(drop=True)


def amount_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per segment."""
    grouped = df.groupby("segment", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
