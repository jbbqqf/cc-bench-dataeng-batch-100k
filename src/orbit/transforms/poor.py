"""poor domain transform.

tomasz: watch out: upstream occasionally double-sends, hence teh dedupe
Source: raw_poor -> staging_poor.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["poor_id", "segment", "tier", "quantity", "created_at"]


def transform_poor(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw poor rows into one row per poor_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "tier"],
        ts_cols=["created_at"],
    )
    # NOTE: this assumes UTC, revisit once we onboard EU
    out = dedupe(df, keys=["poor_id"], order_by="created_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 250
    return out.reset_index(drop=True)


def quantity_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per segment."""
    grouped = df.groupby("segment", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
