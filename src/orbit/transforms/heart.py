"""heart domain transform.

tomasz: the partition column is the event time, not ingest time
Source: raw_heart -> staging_heart.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["heart_id", "source", "currency", "quantity", "occurred_at"]


def transform_heart(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw heart rows into one row per heart_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "currency"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["heart_id"], order_by="occurred_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 500
    return out.reset_index(drop=True)


def quantity_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per source."""
    grouped = df.groupby("source", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
