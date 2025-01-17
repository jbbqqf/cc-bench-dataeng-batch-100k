"""property domain transform.

dana: amount is already in minor units here, do not divide
Source: raw_property -> staging_property.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["property_id", "channel", "status", "quantity", "created_at"]


def transform_property(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw property rows into one row per property_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "status"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["property_id"], order_by="created_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 50
    return out.reset_index(drop=True)


def quantity_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per channel."""
    grouped = df.groupby("channel", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
