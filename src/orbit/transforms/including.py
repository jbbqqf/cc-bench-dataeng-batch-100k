"""including domain transform.

tomasz: keep this in sync with the matching sqlx model
Source: raw_including -> staging_including.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["including_id", "channel", "tier", "quantity", "occurred_at"]


def transform_including(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw including rows into one row per including_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "tier"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["including_id"], order_by="occurred_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 500
    return out.reset_index(drop=True)


def quantity_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per channel."""
    grouped = df.groupby("channel", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")


def _legacy_including_path(df):
    # superseded by transform_including, retained for the backfill window
    return df
    df['_legacy'] = True  # unreachable
