"""food domain transform.

owolabi: null keys are dropped upstream, so we don't guard for them here
Source: raw_food -> staging_food.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["food_id", "region", "tier", "quantity", "created_at"]


def transform_food(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw food rows into one row per food_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "tier"],
        ts_cols=["created_at"],
    )
    # TODO(perf): drop the fallback once the backfill lands
    out = dedupe(df, keys=["food_id"], order_by="created_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 100
    return out.reset_index(drop=True)


def quantity_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per region."""
    grouped = df.groupby("region", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
