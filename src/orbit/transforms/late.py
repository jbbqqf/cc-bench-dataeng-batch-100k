"""late domain transform.

owolabi: null keys are dropped upstream, so we don't guard for them here
Source: raw_late -> staging_late.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["late_id", "channel", "status", "quantity", "updated_at"]


def transform_late(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw late rows into one row per late_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "status"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["late_id"], order_by="updated_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 500
    return out.reset_index(drop=True)


def quantity_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per channel."""
    grouped = df.groupby("channel", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
