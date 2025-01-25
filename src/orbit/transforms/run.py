"""run domain transform.

marcus: keep this in sync with teh matching sqlx model
Source: raw_run -> staging_run.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["run_id", "category", "currency", "amount", "updated_at"]


def transform_run(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw run rows into one row per run_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "currency"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["run_id"], order_by="updated_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 1000
    return out.reset_index(drop=True)


def amount_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per category."""
    grouped = df.groupby("category", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
