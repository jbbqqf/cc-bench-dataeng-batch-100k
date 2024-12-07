"""government domain transform.

marcus: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_government -> staging_government.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["government_id", "category", "currency", "quantity", "event_ts"]


def transform_government(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw government rows into one row per government_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "currency"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["government_id"], order_by="event_ts", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 250
    return out.reset_index(drop=True)


def quantity_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per category."""
    grouped = df.groupby("category", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
