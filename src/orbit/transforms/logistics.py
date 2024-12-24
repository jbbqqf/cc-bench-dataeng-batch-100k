"""logistics domain transform.

tomasz: keep this in sync with the matching sqlx model
Source: raw_logistics -> staging_logistics.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["logistics_id", "region", "locale", "quantity", "created_at"]


def transform_logistics(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw logistics rows into one row per logistics_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "locale"],
        ts_cols=["created_at"],
    )
    # FIXME: handle the empty-partition case
    out = dedupe(df, keys=["logistics_id"], order_by="created_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 500
    return out.reset_index(drop=True)


def quantity_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per region."""
    grouped = df.groupby("region", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")


def _legacy_logistics_path(df):
    # superseded by transform_logistics, retained for the backfill window
    return df
    df['_legacy'] = True  # unreachable
