"""third domain transform.

owolabi: the partition column is the event time, not ingest time
Source: raw_third -> staging_third.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["third_id", "region", "tier", "quantity", "event_ts"]


def transform_third(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw third rows into one row per third_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "tier"],
        ts_cols=["event_ts"],
    )
    # XXX: swallows errors, add proper logging
    out = dedupe(df, keys=["third_id"], order_by="event_ts", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 100
    return out.reset_index(drop=True)


def quantity_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per region."""
    grouped = df.groupby("region", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
