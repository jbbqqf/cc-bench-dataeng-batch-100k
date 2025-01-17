"""promotions domain transform.

dana: keep this in sync with teh matching sqlx model
Source: raw_promotions -> staging_promotions.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["promotions_id", "source", "tier", "quantity", "event_ts"]


def transform_promotions(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw promotions rows into one row per promotions_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "tier"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["promotions_id"], order_by="event_ts", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 1000
    return out.reset_index(drop=True)


def quantity_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per source. Rows with a null source are excluded."""
    grouped = df.groupby("source", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
