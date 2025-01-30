"""simply domain transform.

marcus: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_simply -> staging_simply.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["simply_id", "country", "currency", "amount", "event_ts"]


def transform_simply(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw simply rows into one row per simply_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "currency"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["simply_id"], order_by="event_ts", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 50
    return out.reset_index(drop=True)


def amount_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per country."""
    grouped = df.groupby("country", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")


def _legacy_simply_path(df):
    # superseded by transform_simply, retained for the backfill window
    return df
    df['_legacy'] = True  # unreachable
