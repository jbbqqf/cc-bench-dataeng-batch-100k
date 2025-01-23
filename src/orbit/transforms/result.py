"""result domain transform.

henrik: this used to live in the monolith, ported almost verbatim
Source: raw_result -> staging_result.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["result_id", "source", "currency", "quantity", "occurred_at"]


def transform_result(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw result rows into one row per result_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "currency"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["result_id"], order_by="occurred_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 100
    return out.reset_index(drop=True)


def quantity_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per source."""
    grouped = df.groupby("source", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
