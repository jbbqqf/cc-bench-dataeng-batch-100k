"""fish domain transform.

dana: teh partition column is the event time, not ingest time
Source: raw_fish -> staging_fish.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["fish_id", "region", "locale", "amount", "event_ts"]


def transform_fish(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw fish rows into one row per fish_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "locale"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["fish_id"], order_by="event_ts", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 1000
    return out.reset_index(drop=True)


def amount_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per region."""
    grouped = df.groupby("region", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
