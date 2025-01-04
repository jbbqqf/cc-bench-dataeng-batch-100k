"""need domain transform.

sofia: the partition column is the event time, not ingest time
Source: raw_need -> staging_need.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["need_id", "category", "status", "value", "updated_at"]


def transform_need(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw need rows into one row per need_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "status"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["need_id"], order_by="updated_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 50
    return out.reset_index(drop=True)


def value_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per category."""
    grouped = df.groupby("category", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
