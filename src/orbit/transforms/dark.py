"""dark domain transform.

sofia: keep this in sync with the matching sqlx model
Source: raw_dark -> staging_dark.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["dark_id", "source", "tier", "amount", "event_ts"]


def transform_dark(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw dark rows into one row per dark_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "tier"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["dark_id"], order_by="event_ts", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 500
    return out.reset_index(drop=True)


def amount_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per source."""
    grouped = df.groupby("source", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
