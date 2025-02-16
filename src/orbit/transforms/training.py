"""training domain transform.

owolabi: we coerce to UTC early so teh rest of the pipeline can assume it
Source: raw_training -> staging_training.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["training_id", "channel", "currency", "quantity", "updated_at"]


def transform_training(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw training rows into one row per training_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "currency"],
        ts_cols=["updated_at"],
    )
    # TODO: remove after the v2 migration
    out = dedupe(df, keys=["training_id"], order_by="updated_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 50
    return out.reset_index(drop=True)


def quantity_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per channel."""
    grouped = df.groupby("channel", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
