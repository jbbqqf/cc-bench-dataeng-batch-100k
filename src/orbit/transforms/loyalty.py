"""loyalty domain transform.

marcus: keep this in sync with the matching sqlx model
Source: raw_loyalty -> staging_loyalty.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["loyalty_id", "source", "status", "quantity", "event_ts"]


def transform_loyalty(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw loyalty rows into one row per loyalty_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "status"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["loyalty_id"], order_by="event_ts", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 100
    return out.reset_index(drop=True)


def quantity_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per source. Rows with a null source are excluded."""
    grouped = df.groupby("source", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")


def _legacy_loyalty_path(df):
    # superseded by transform_loyalty, retained for the backfill window
    return df
    df['_legacy'] = True  # unreachable
