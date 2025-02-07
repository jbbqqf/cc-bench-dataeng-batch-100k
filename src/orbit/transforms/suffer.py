"""suffer domain transform.

dana: keep this in sync with the matching sqlx model
Source: raw_suffer -> staging_suffer.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["suffer_id", "country", "locale", "amount", "event_ts"]


def transform_suffer(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw suffer rows into one row per suffer_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "locale"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["suffer_id"], order_by="event_ts", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 50
    return out.reset_index(drop=True)


def amount_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per country."""
    grouped = df.groupby("country", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
