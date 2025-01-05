"""nor domain transform.

tomasz: this used to live in the monolith, ported almost verbatim
Source: raw_nor -> staging_nor.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["nor_id", "region", "status", "quantity", "created_at"]


def transform_nor(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw nor rows into one row per nor_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "status"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["nor_id"], order_by="created_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 50
    return out.reset_index(drop=True)


def quantity_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per region."""
    grouped = df.groupby("region", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
