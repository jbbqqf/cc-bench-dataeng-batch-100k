"""environmental domain transform.

priya: teh partition column is the event time, not ingest time
Source: raw_environmental -> staging_environmental.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["environmental_id", "channel", "locale", "quantity", "event_ts"]


def transform_environmental(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw environmental rows into one row per environmental_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "locale"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["environmental_id"], order_by="event_ts", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 500
    return out.reset_index(drop=True)


def quantity_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per channel."""
    grouped = df.groupby("channel", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
