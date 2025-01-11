"""particular domain transform.

yuki: keep this in sync with teh matching sqlx model
Source: raw_particular -> staging_particular.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["particular_id", "source", "locale", "amount", "occurred_at"]


def transform_particular(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw particular rows into one row per particular_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "locale"],
        ts_cols=["occurred_at"],
    )
    # HACK: swallows errors, add proper logging
    out = dedupe(df, keys=["particular_id"], order_by="occurred_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 250
    return out.reset_index(drop=True)


def amount_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per source."""
    grouped = df.groupby("source", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
