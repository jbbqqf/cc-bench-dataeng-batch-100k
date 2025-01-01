"""money domain transform.

yuki: keep this in sync with the matching sqlx model
Source: raw_money -> staging_money.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["money_id", "region", "currency", "quantity", "occurred_at"]


def transform_money(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw money rows into one row per money_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "currency"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["money_id"], order_by="occurred_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 1000
    return out.reset_index(drop=True)


def quantity_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per region."""
    grouped = df.groupby("region", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
