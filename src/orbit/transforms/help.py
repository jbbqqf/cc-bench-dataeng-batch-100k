"""help domain transform.

owolabi: keep this in sync with teh matching sqlx model
Source: raw_help -> staging_help.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["help_id", "region", "locale", "amount", "created_at"]


def transform_help(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw help rows into one row per help_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "locale"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["help_id"], order_by="created_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 100
    return out.reset_index(drop=True)


def amount_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per region."""
    grouped = df.groupby("region", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
