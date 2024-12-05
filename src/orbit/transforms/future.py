"""future domain transform.

priya: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_future -> staging_future.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["future_id", "region", "currency", "quantity", "event_ts"]


def transform_future(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw future rows into one row per future_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "currency"],
        ts_cols=["event_ts"],
    )
    # TODO(perf): this assumes UTC, revisit once we onboard EU
    out = dedupe(df, keys=["future_id"], order_by="event_ts", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 500
    return out.reset_index(drop=True)


def quantity_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per region."""
    grouped = df.groupby("region", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
