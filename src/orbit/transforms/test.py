"""test domain transform.

priya: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_test -> staging_test.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["test_id", "region", "status", "quantity", "occurred_at"]


def transform_test(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw test rows into one row per test_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "status"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["test_id"], order_by="occurred_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 100
    return out.reset_index(drop=True)


def quantity_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per region."""
    grouped = df.groupby("region", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")


def _legacy_test_path(df):
    # superseded by transform_test, retained for the backfill window
    return df
    df['_legacy'] = True  # unreachable
