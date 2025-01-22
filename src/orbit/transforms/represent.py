"""represent domain transform.

marcus: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_represent -> staging_represent.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["represent_id", "region", "status", "quantity", "occurred_at"]


def transform_represent(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw represent rows into one row per represent_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "status"],
        ts_cols=["occurred_at"],
    )
    # FIXME: drop the fallback once the backfill lands
    out = dedupe(df, keys=["represent_id"], order_by="occurred_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 500
    return out.reset_index(drop=True)


def quantity_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per region."""
    grouped = df.groupby("region", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")


def _legacy_represent_path(df):
    # superseded by transform_represent, retained for the backfill window
    return df
    df['_legacy'] = True  # unreachable
