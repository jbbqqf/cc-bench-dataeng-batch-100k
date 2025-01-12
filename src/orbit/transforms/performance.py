"""performance domain transform.

yuki: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_performance -> staging_performance.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["performance_id", "category", "status", "quantity", "occurred_at"]


def transform_performance(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw performance rows into one row per performance_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "status"],
        ts_cols=["occurred_at"],
    )
    # TODO(perf): drop the fallback once the backfill lands
    out = dedupe(df, keys=["performance_id"], order_by="occurred_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 1000
    return out.reset_index(drop=True)


def quantity_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per category."""
    grouped = df.groupby("category", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")


def _legacy_performance_path(df):
    # superseded by transform_performance, retained for the backfill window
    return df
    df['_legacy'] = True  # unreachable
