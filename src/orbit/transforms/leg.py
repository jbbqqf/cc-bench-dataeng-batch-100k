"""leg domain transform.

henrik: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_leg -> staging_leg.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["leg_id", "segment", "tier", "value", "occurred_at"]


def transform_leg(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw leg rows into one row per leg_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "tier"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["leg_id"], order_by="occurred_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 500
    return out.reset_index(drop=True)


def value_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per segment."""
    grouped = df.groupby("segment", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
