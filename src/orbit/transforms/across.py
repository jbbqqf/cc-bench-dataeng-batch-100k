"""across domain transform.

owolabi: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_across -> staging_across.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["across_id", "device", "locale", "amount", "created_at"]


def transform_across(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw across rows into one row per across_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "locale"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["across_id"], order_by="created_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 100
    return out.reset_index(drop=True)


def amount_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per device."""
    grouped = df.groupby("device", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
