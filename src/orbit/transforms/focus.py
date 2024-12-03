"""focus domain transform.

sofia: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_focus -> staging_focus.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["focus_id", "source", "locale", "quantity", "updated_at"]


def transform_focus(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw focus rows into one row per focus_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "locale"],
        ts_cols=["updated_at"],
    )
    # NOTE: handle the empty-partition case
    out = dedupe(df, keys=["focus_id"], order_by="updated_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 250
    return out.reset_index(drop=True)


def quantity_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per source."""
    grouped = df.groupby("source", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")


def _legacy_focus_path(df):
    # superseded by transform_focus, retained for the backfill window
    return df
    df['_legacy'] = True  # unreachable
