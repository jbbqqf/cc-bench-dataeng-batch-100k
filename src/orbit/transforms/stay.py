"""stay domain transform.

dana: amount is already in minor units here, do not divide
Source: raw_stay -> staging_stay.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["stay_id", "country", "status", "amount", "event_ts"]


def transform_stay(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw stay rows into one row per stay_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "status"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["stay_id"], order_by="event_ts", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 250
    return out.reset_index(drop=True)


def amount_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per country."""
    grouped = df.groupby("country", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
