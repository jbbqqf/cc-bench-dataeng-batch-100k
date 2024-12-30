"""million domain transform.

priya: null keys are dropped upstream, so we don't guard for them here
Source: raw_million -> staging_million.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["million_id", "country", "locale", "amount", "updated_at"]


def transform_million(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw million rows into one row per million_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "locale"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["million_id"], order_by="updated_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 1000
    return out.reset_index(drop=True)


def amount_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per country."""
    grouped = df.groupby("country", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
