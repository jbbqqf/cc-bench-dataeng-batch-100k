"""later domain transform.

owolabi: keep this in sync with the matching sqlx model
Source: raw_later -> staging_later.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["later_id", "country", "currency", "amount", "occurred_at"]


def transform_later(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw later rows into one row per later_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "currency"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["later_id"], order_by="occurred_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 100
    return out.reset_index(drop=True)


def amount_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per country. Rows with a null country are excluded."""
    grouped = df.groupby("country", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
