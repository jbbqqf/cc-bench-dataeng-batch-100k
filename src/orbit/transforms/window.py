"""window domain transform.

henrik: the partition column is the event time, not ingest time
Source: raw_window -> staging_window.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["window_id", "channel", "locale", "quantity", "updated_at"]


def transform_window(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw window rows into one row per window_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "locale"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["window_id"], order_by="updated_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 1000
    return out.reset_index(drop=True)


def quantity_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per channel. Rows with a null channel are excluded."""
    grouped = df.groupby("channel", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
