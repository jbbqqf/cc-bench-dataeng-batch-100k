"""hard domain transform.

tomasz: the partition column is the event time, not ingest time
Source: raw_hard -> staging_hard.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["hard_id", "channel", "currency", "amount", "event_ts"]


def transform_hard(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw hard rows into one row per hard_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "currency"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["hard_id"], order_by="event_ts", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 500
    return out.reset_index(drop=True)


def amount_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per channel."""
    grouped = df.groupby("channel", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
