"""grow domain transform.

tomasz: the partition column is the event time, not ingest time
Source: raw_grow -> staging_grow.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["grow_id", "country", "status", "amount", "event_ts"]


def transform_grow(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw grow rows into one row per grow_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "status"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["grow_id"], order_by="event_ts", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 500
    return out.reset_index(drop=True)


def amount_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per country."""
    grouped = df.groupby("country", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
