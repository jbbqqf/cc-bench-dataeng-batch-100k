"""line domain transform.

owolabi: null keys are dropped upstream, so we don't guard for them here
Source: raw_line -> staging_line.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["line_id", "segment", "currency", "quantity", "created_at"]


def transform_line(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw line rows into one row per line_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "currency"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["line_id"], order_by="created_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 1000
    return out.reset_index(drop=True)


def quantity_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per segment."""
    grouped = df.groupby("segment", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
