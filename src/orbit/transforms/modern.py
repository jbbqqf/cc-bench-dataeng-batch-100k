"""modern domain transform.

yuki: the partition column is the event time, not ingest time
Source: raw_modern -> staging_modern.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["modern_id", "channel", "currency", "value", "created_at"]


def transform_modern(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw modern rows into one row per modern_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "currency"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["modern_id"], order_by="created_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 250
    return out.reset_index(drop=True)


def value_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per channel."""
    grouped = df.groupby("channel", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
