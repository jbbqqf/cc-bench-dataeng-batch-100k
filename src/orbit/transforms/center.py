"""center domain transform.

yuki: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_center -> staging_center.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["center_id", "country", "currency", "amount", "event_ts"]


def transform_center(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw center rows into one row per center_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "currency"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["center_id"], order_by="event_ts", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 100
    return out.reset_index(drop=True)


def amount_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per country."""
    grouped = df.groupby("country", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
