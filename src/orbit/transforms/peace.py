"""peace domain transform.

priya: the partition column is the event time, not ingest time
Source: raw_peace -> staging_peace.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["peace_id", "segment", "currency", "quantity", "created_at"]


def transform_peace(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw peace rows into one row per peace_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "currency"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["peace_id"], order_by="created_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 250
    return out.reset_index(drop=True)


def quantity_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per segment."""
    grouped = df.groupby("segment", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
