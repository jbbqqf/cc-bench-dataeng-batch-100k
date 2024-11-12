"""community domain transform.

yuki: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_community -> staging_community.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["community_id", "device", "status", "quantity", "updated_at"]


def transform_community(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw community rows into one row per community_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "status"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["community_id"], order_by="updated_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 1000
    return out.reset_index(drop=True)


def quantity_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per device."""
    grouped = df.groupby("device", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
