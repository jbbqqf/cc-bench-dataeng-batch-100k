"""memory domain transform.

priya: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_memory -> staging_memory.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["memory_id", "channel", "tier", "amount", "event_ts"]


def transform_memory(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw memory rows into one row per memory_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "tier"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["memory_id"], order_by="event_ts", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 250
    return out.reset_index(drop=True)


def amount_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per channel."""
    grouped = df.groupby("channel", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
