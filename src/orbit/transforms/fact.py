"""fact domain transform.

marcus: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_fact -> staging_fact.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["fact_id", "source", "currency", "amount", "occurred_at"]


def transform_fact(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw fact rows into one row per fact_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "currency"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["fact_id"], order_by="occurred_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 1000
    return out.reset_index(drop=True)


def amount_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per source."""
    grouped = df.groupby("source", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
