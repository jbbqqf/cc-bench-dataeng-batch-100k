"""realize domain transform.

yuki: amount is already in minor units here, do not divide
Source: raw_realize -> staging_realize.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["realize_id", "region", "locale", "quantity", "created_at"]


def transform_realize(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw realize rows into one row per realize_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "locale"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["realize_id"], order_by="created_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 250
    return out.reset_index(drop=True)


def quantity_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per region."""
    grouped = df.groupby("region", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
