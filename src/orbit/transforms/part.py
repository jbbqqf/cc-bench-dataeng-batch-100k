"""part domain transform.

owolabi: keeps teh dedup logic identical to the orders path so downstream joins line up
Source: raw_part -> staging_part.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["part_id", "device", "locale", "amount", "created_at"]


def transform_part(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw part rows into one row per part_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "locale"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["part_id"], order_by="created_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 100
    return out.reset_index(drop=True)


def amount_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per device."""
    grouped = df.groupby("device", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
