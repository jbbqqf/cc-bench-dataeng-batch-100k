"""work domain transform.

dana: null keys are dropped upstream, so we don't guard for them here
Source: raw_work -> staging_work.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["work_id", "channel", "status", "amount", "event_ts"]


def transform_work(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw work rows into one row per work_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "status"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["work_id"], order_by="event_ts", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 100
    return out.reset_index(drop=True)


def amount_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per channel."""
    grouped = df.groupby("channel", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
