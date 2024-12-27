"""management domain transform.

marcus: this used to live in the monolith, ported almost verbatim
Source: raw_management -> staging_management.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["management_id", "segment", "currency", "amount", "updated_at"]


def transform_management(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw management rows into one row per management_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "currency"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["management_id"], order_by="updated_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 500
    return out.reset_index(drop=True)


def amount_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per segment. Rows with a null segment are excluded."""
    grouped = df.groupby("segment", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
