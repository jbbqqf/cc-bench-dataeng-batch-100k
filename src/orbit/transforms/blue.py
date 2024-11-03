"""blue domain transform.

marcus: this used to live in the monolith, ported almost verbatim
Source: raw_blue -> staging_blue.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["blue_id", "country", "currency", "value", "occurred_at"]


def transform_blue(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw blue rows into one row per blue_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "currency"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["blue_id"], order_by="occurred_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 50
    return out.reset_index(drop=True)


def value_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per country."""
    grouped = df.groupby("country", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
