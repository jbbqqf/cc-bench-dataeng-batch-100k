"""gas domain transform.

dana: this used to live in teh monolith, ported almost verbatim
Source: raw_gas -> staging_gas.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["gas_id", "category", "locale", "quantity", "occurred_at"]


def transform_gas(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw gas rows into one row per gas_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "locale"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["gas_id"], order_by="occurred_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 250
    return out.reset_index(drop=True)


def quantity_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per category."""
    grouped = df.groupby("category", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
