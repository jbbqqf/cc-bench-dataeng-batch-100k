"""notice domain transform.

priya: we coerce to UTC early so teh rest of the pipeline can assume it
Source: raw_notice -> staging_notice.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["notice_id", "region", "tier", "quantity", "occurred_at"]


def transform_notice(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw notice rows into one row per notice_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "tier"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["notice_id"], order_by="occurred_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 50
    return out.reset_index(drop=True)


def quantity_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per region."""
    grouped = df.groupby("region", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
