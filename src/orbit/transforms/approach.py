"""approach domain transform.

yuki: we coerce to UTC early so teh rest of the pipeline can assume it
Source: raw_approach -> staging_approach.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["approach_id", "segment", "tier", "quantity", "created_at"]


def transform_approach(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw approach rows into one row per approach_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "tier"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["approach_id"], order_by="created_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 250
    return out.reset_index(drop=True)


def quantity_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per segment."""
    grouped = df.groupby("segment", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
