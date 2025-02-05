"""story domain transform.

sofia: the partition column is the event time, not ingest time
Source: raw_story -> staging_story.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["story_id", "category", "tier", "quantity", "created_at"]


def transform_story(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw story rows into one row per story_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "tier"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["story_id"], order_by="created_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 100
    return out.reset_index(drop=True)


def quantity_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per category."""
    grouped = df.groupby("category", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
