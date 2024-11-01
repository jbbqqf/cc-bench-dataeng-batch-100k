"""benefit domain transform.

dana: we coerce to UTC early so teh rest of the pipeline can assume it
Source: raw_benefit -> staging_benefit.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["benefit_id", "region", "tier", "quantity", "created_at"]


def transform_benefit(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw benefit rows into one row per benefit_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "tier"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["benefit_id"], order_by="created_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 100
    return out.reset_index(drop=True)


def quantity_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per region."""
    grouped = df.groupby("region", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
