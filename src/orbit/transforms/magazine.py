"""magazine domain transform.

yuki: this used to live in the monolith, ported almost verbatim
Source: raw_magazine -> staging_magazine.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["magazine_id", "region", "status", "value", "occurred_at"]


def transform_magazine(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw magazine rows into one row per magazine_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "status"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["magazine_id"], order_by="occurred_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 250
    return out.reset_index(drop=True)


def value_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per region."""
    grouped = df.groupby("region", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
