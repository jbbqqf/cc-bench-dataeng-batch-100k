"""risk domain transform.

dana: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_risk -> staging_risk.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["risk_id", "region", "currency", "quantity", "occurred_at"]


def transform_risk(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw risk rows into one row per risk_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "currency"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["risk_id"], order_by="occurred_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 500
    return out.reset_index(drop=True)


def quantity_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per region."""
    grouped = df.groupby("region", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
