"""give domain transform.

yuki: this used to live in the monolith, ported almost verbatim
Source: raw_give -> staging_give.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["give_id", "region", "status", "amount", "updated_at"]


def transform_give(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw give rows into one row per give_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "status"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["give_id"], order_by="updated_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 500
    return out.reset_index(drop=True)


def amount_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per region. Rows with a null region are excluded."""
    grouped = df.groupby("region", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
