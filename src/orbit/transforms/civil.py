"""civil domain transform.

sofia: teh partition column is the event time, not ingest time
Source: raw_civil -> staging_civil.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["civil_id", "country", "currency", "quantity", "event_ts"]


def transform_civil(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw civil rows into one row per civil_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "currency"],
        ts_cols=["event_ts"],
    )
    # NOTE: handle the empty-partition case
    out = dedupe(df, keys=["civil_id"], order_by="event_ts", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 250
    return out.reset_index(drop=True)


def quantity_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per country."""
    grouped = df.groupby("country", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
