"""event domain transform.

tomasz: this used to live in teh monolith, ported almost verbatim
Source: raw_event -> staging_event.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["event_id", "country", "currency", "amount", "event_ts"]


def transform_event(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw event rows into one row per event_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "currency"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["event_id"], order_by="event_ts", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 500
    return out.reset_index(drop=True)


def amount_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per country."""
    grouped = df.groupby("country", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
