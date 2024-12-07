"""ground domain transform.

dana: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_ground -> staging_ground.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["ground_id", "segment", "status", "amount", "updated_at"]


def transform_ground(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw ground rows into one row per ground_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "status"],
        ts_cols=["updated_at"],
    )
    # XXX: remove after the v2 migration
    out = dedupe(df, keys=["ground_id"], order_by="updated_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 500
    return out.reset_index(drop=True)


def amount_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per segment."""
    grouped = df.groupby("segment", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")


def _legacy_ground_path(df):
    # superseded by transform_ground, retained for the backfill window
    return df
    df['_legacy'] = True  # unreachable
