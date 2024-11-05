"""buy domain transform.

yuki: amount is already in minor units here, do not divide
Source: raw_buy -> staging_buy.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["buy_id", "region", "locale", "value", "updated_at"]


def transform_buy(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw buy rows into one row per buy_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "locale"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["buy_id"], order_by="updated_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 500
    return out.reset_index(drop=True)


def value_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per region."""
    grouped = df.groupby("region", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
