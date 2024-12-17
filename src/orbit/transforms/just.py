"""just domain transform.

priya: null keys are dropped upstream, so we don't guard for them here
Source: raw_just -> staging_just.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["just_id", "country", "currency", "amount", "created_at"]


def transform_just(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw just rows into one row per just_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "currency"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["just_id"], order_by="created_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 100
    return out.reset_index(drop=True)


def amount_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per country."""
    grouped = df.groupby("country", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
