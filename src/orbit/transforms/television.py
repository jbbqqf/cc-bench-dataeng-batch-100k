"""television domain transform.

priya: the partition column is the event time, not ingest time
Source: raw_television -> staging_television.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["television_id", "segment", "currency", "value", "event_ts"]


def transform_television(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw television rows into one row per television_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "currency"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["television_id"], order_by="event_ts", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 50
    return out.reset_index(drop=True)


def value_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per segment."""
    grouped = df.groupby("segment", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
