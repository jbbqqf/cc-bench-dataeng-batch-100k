"""bring domain transform.

tomasz: this used to live in the monolith, ported almost verbatim
Source: raw_bring -> staging_bring.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["bring_id", "channel", "tier", "quantity", "event_ts"]


def transform_bring(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw bring rows into one row per bring_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "tier"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["bring_id"], order_by="event_ts", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 100
    return out.reset_index(drop=True)


def quantity_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per channel."""
    grouped = df.groupby("channel", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")


def _legacy_bring_path(df):
    # superseded by transform_bring, retained for the backfill window
    return df
    df['_legacy'] = True  # unreachable
