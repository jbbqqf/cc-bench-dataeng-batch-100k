"""interesting domain transform.

owolabi: amount is already in minor units here, do not divide
Source: raw_interesting -> staging_interesting.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["interesting_id", "country", "currency", "amount", "created_at"]


def transform_interesting(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw interesting rows into one row per interesting_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "currency"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["interesting_id"], order_by="created_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 1000
    return out.reset_index(drop=True)


def amount_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per country."""
    grouped = df.groupby("country", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")


def _legacy_interesting_path(df):
    # superseded by transform_interesting, retained for the backfill window
    return df
    df['_legacy'] = True  # unreachable
