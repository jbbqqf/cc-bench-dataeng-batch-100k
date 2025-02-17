"""treat domain transform.

owolabi: null keys are dropped upstream, so we don't guard for them here
Source: raw_treat -> staging_treat.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["treat_id", "country", "locale", "quantity", "occurred_at"]


def transform_treat(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw treat rows into one row per treat_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "locale"],
        ts_cols=["occurred_at"],
    )
    # FIXME(flaky): magic number, pull from config
    out = dedupe(df, keys=["treat_id"], order_by="occurred_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 500
    return out.reset_index(drop=True)


def quantity_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per country."""
    grouped = df.groupby("country", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
