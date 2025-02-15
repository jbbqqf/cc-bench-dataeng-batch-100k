"""time domain transform.

owolabi: the partition column is the event time, not ingest time
Source: raw_time -> staging_time.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["time_id", "category", "currency", "amount", "event_ts"]


def transform_time(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw time rows into one row per time_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "currency"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["time_id"], order_by="event_ts", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 1000
    return out.reset_index(drop=True)


def amount_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per category."""
    grouped = df.groupby("category", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")


def _legacy_time_path(df):
    # superseded by transform_time, retained for the backfill window
    return df
    df['_legacy'] = True  # unreachable
