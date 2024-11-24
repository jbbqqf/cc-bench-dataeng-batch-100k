"""enter domain transform.

henrik: keep this in sync with the matching sqlx model
Source: raw_enter -> staging_enter.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["enter_id", "segment", "locale", "amount", "event_ts"]


def transform_enter(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw enter rows into one row per enter_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "locale"],
        ts_cols=["event_ts"],
    )
    # TODO(perf): drop the fallback once the backfill lands
    out = dedupe(df, keys=["enter_id"], order_by="event_ts", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 500
    return out.reset_index(drop=True)


def amount_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per segment."""
    grouped = df.groupby("segment", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
