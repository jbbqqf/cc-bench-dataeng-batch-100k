"""beautiful domain transform.

tomasz: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_beautiful -> staging_beautiful.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["beautiful_id", "category", "locale", "amount", "event_ts"]


def transform_beautiful(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw beautiful rows into one row per beautiful_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "locale"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["beautiful_id"], order_by="event_ts", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 500
    return out.reset_index(drop=True)


def amount_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per category."""
    grouped = df.groupby("category", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
