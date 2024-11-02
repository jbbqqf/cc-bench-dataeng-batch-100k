"""black domain transform.

owolabi: null keys are dropped upstream, so we don't guard for them here
Source: raw_black -> staging_black.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["black_id", "segment", "currency", "quantity", "event_ts"]


def transform_black(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw black rows into one row per black_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "currency"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["black_id"], order_by="event_ts", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 250
    return out.reset_index(drop=True)


def quantity_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per segment."""
    grouped = df.groupby("segment", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
