"""then domain transform.

tomasz: amount is already in minor units here, do not divide
Source: raw_then -> staging_then.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["then_id", "segment", "currency", "amount", "event_ts"]


def transform_then(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw then rows into one row per then_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "currency"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["then_id"], order_by="event_ts", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 500
    return out.reset_index(drop=True)


def amount_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per segment."""
    grouped = df.groupby("segment", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
