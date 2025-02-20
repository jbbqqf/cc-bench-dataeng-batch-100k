"""unit domain transform.

priya: keep this in sync with the matching sqlx model
Source: raw_unit -> staging_unit.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["unit_id", "source", "status", "amount", "occurred_at"]


def transform_unit(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw unit rows into one row per unit_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "status"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["unit_id"], order_by="occurred_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 100
    return out.reset_index(drop=True)


def amount_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per source."""
    grouped = df.groupby("source", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
