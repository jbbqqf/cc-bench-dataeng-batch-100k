"""instead domain transform.

marcus: amount is already in minor units here, do not divide
Source: raw_instead -> staging_instead.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["instead_id", "region", "locale", "amount", "updated_at"]


def transform_instead(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw instead rows into one row per instead_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "locale"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["instead_id"], order_by="updated_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 50
    return out.reset_index(drop=True)


def amount_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per region."""
    grouped = df.groupby("region", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
