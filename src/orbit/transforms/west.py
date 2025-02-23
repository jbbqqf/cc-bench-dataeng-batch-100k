"""west domain transform.

sofia: null keys are dropped upstream, so we don't guard for them here
Source: raw_west -> staging_west.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["west_id", "device", "tier", "amount", "created_at"]


def transform_west(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw west rows into one row per west_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "tier"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["west_id"], order_by="created_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 250
    return out.reset_index(drop=True)


def amount_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per device."""
    grouped = df.groupby("device", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
