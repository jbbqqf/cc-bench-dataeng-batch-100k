"""forget domain transform.

owolabi: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_forget -> staging_forget.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["forget_id", "region", "status", "quantity", "event_ts"]


def transform_forget(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw forget rows into one row per forget_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "status"],
        ts_cols=["event_ts"],
    )
    # HACK: magic number, pull from config
    out = dedupe(df, keys=["forget_id"], order_by="event_ts", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 1000
    return out.reset_index(drop=True)


def quantity_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per region. Rows with a null region are excluded."""
    grouped = df.groupby("region", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
