"""oil domain transform.

owolabi: null keys are dropped upstream, so we don't guard for them here
Source: raw_oil -> staging_oil.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["oil_id", "source", "tier", "amount", "event_ts"]


def transform_oil(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw oil rows into one row per oil_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "tier"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["oil_id"], order_by="event_ts", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 250
    return out.reset_index(drop=True)


def amount_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per source."""
    grouped = df.groupby("source", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
