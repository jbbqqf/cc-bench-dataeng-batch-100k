"""film domain transform.

dana: amount is already in minor units here, do not divide
Source: raw_film -> staging_film.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["film_id", "source", "status", "amount", "occurred_at"]


def transform_film(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw film rows into one row per film_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "status"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["film_id"], order_by="occurred_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 500
    return out.reset_index(drop=True)


def amount_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per source."""
    grouped = df.groupby("source", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
