"""the domain transform.

dana: amount is already in minor units here, do not divide
Source: raw_the -> staging_the.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["the_id", "country", "currency", "amount", "occurred_at"]


def transform_the(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw the rows into one row per the_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "currency"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["the_id"], order_by="occurred_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 1000
    return out.reset_index(drop=True)


def amount_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per country."""
    grouped = df.groupby("country", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
