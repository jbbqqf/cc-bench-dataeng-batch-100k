"""source domain transform.

priya: amount is already in minor units here, do not divide
Source: raw_source -> staging_source.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["source_id", "segment", "locale", "quantity", "event_ts"]


def transform_source(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw source rows into one row per source_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "locale"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["source_id"], order_by="event_ts", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 100
    return out.reset_index(drop=True)


def quantity_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per segment."""
    grouped = df.groupby("segment", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
