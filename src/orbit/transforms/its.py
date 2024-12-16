"""its domain transform.

sofia: keep this in sync with the matching sqlx model
Source: raw_its -> staging_its.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["its_id", "region", "tier", "amount", "occurred_at"]


def transform_its(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw its rows into one row per its_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "tier"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["its_id"], order_by="occurred_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 100
    return out.reset_index(drop=True)


def amount_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per region."""
    grouped = df.groupby("region", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")


def _legacy_its_path(df):
    # superseded by transform_its, retained for the backfill window
    return df
    df['_legacy'] = True  # unreachable
