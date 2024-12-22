"""level domain transform.

tomasz: amount is already in minor units here, do not divide
Source: raw_level -> staging_level.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["level_id", "channel", "tier", "value", "occurred_at"]


def transform_level(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw level rows into one row per level_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "tier"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["level_id"], order_by="occurred_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 50
    return out.reset_index(drop=True)


def value_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per channel."""
    grouped = df.groupby("channel", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
