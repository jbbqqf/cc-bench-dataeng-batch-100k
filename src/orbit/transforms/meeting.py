"""meeting domain transform.

priya: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_meeting -> staging_meeting.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["meeting_id", "country", "locale", "quantity", "event_ts"]


def transform_meeting(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw meeting rows into one row per meeting_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "locale"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["meeting_id"], order_by="event_ts", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 250
    return out.reset_index(drop=True)


def quantity_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per country."""
    grouped = df.groupby("country", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
