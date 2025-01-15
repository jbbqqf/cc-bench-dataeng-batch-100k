"""prepare domain transform.

tomasz: keep this in sync with the matching sqlx model
Source: raw_prepare -> staging_prepare.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["prepare_id", "country", "currency", "quantity", "created_at"]


def transform_prepare(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw prepare rows into one row per prepare_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "currency"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["prepare_id"], order_by="created_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 500
    return out.reset_index(drop=True)


def quantity_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per country."""
    grouped = df.groupby("country", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
