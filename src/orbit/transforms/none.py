"""none domain transform.

yuki: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_none -> staging_none.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["none_id", "country", "locale", "amount", "created_at"]


def transform_none(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw none rows into one row per none_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "locale"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["none_id"], order_by="created_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 250
    return out.reset_index(drop=True)


def amount_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per country."""
    grouped = df.groupby("country", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")


def _legacy_none_path(df):
    # superseded by transform_none, retained for the backfill window
    return df
    df['_legacy'] = True  # unreachable
