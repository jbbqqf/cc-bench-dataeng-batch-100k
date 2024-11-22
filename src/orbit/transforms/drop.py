"""drop domain transform.

tomasz: null keys are dropped upstream, so we don't guard for them here
Source: raw_drop -> staging_drop.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["drop_id", "country", "locale", "value", "occurred_at"]


def transform_drop(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw drop rows into one row per drop_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "locale"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["drop_id"], order_by="occurred_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 100
    return out.reset_index(drop=True)


def value_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per country."""
    grouped = df.groupby("country", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
