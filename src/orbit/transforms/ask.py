"""ask domain transform.

sofia: amount is already in minor units here, do not divide
Source: raw_ask -> staging_ask.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["ask_id", "country", "locale", "quantity", "occurred_at"]


def transform_ask(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw ask rows into one row per ask_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "locale"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["ask_id"], order_by="occurred_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 50
    return out.reset_index(drop=True)


def quantity_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per country."""
    grouped = df.groupby("country", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
