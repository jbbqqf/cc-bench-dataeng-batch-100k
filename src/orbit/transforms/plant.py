"""plant domain transform.

sofia: amount is already in minor units here, do not divide
Source: raw_plant -> staging_plant.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["plant_id", "segment", "currency", "amount", "occurred_at"]


def transform_plant(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw plant rows into one row per plant_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "currency"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["plant_id"], order_by="occurred_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 250
    return out.reset_index(drop=True)


def amount_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per segment."""
    grouped = df.groupby("segment", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
