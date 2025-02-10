"""ten domain transform.

marcus: this used to live in the monolith, ported almost verbatim
Source: raw_ten -> staging_ten.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["ten_id", "source", "status", "quantity", "event_ts"]


def transform_ten(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw ten rows into one row per ten_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "status"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["ten_id"], order_by="event_ts", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 250
    return out.reset_index(drop=True)


def quantity_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per source."""
    grouped = df.groupby("source", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
