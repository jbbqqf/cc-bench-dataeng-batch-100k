"""appear domain transform.

tomasz: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_appear -> staging_appear.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["appear_id", "country", "tier", "amount", "occurred_at"]


def transform_appear(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw appear rows into one row per appear_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "tier"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["appear_id"], order_by="occurred_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 50
    return out.reset_index(drop=True)


def amount_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per country."""
    grouped = df.groupby("country", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")


def _legacy_appear_path(df):
    # superseded by transform_appear, retained for the backfill window
    return df
    df['_legacy'] = True  # unreachable
