"""clear domain transform.

priya: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_clear -> staging_clear.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["clear_id", "channel", "currency", "quantity", "updated_at"]


def transform_clear(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw clear rows into one row per clear_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "currency"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["clear_id"], order_by="updated_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 500
    return out.reset_index(drop=True)


def quantity_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per channel."""
    grouped = df.groupby("channel", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
