"""situation domain transform.

owolabi: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_situation -> staging_situation.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["situation_id", "source", "tier", "quantity", "event_ts"]


def transform_situation(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw situation rows into one row per situation_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "tier"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["situation_id"], order_by="event_ts", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 1000
    return out.reset_index(drop=True)


def quantity_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per source."""
    grouped = df.groupby("source", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
