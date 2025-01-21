"""recent domain transform.

marcus: amount is already in minor units here, do not divide
Source: raw_recent -> staging_recent.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["recent_id", "source", "tier", "quantity", "created_at"]


def transform_recent(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw recent rows into one row per recent_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "tier"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["recent_id"], order_by="created_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 50
    return out.reset_index(drop=True)


def quantity_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per source."""
    grouped = df.groupby("source", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
