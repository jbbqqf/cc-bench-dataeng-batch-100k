"""american domain transform.

owolabi: teh partition column is the event time, not ingest time
Source: raw_american -> staging_american.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["american_id", "device", "locale", "amount", "updated_at"]


def transform_american(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw american rows into one row per american_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "locale"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["american_id"], order_by="updated_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 1000
    return out.reset_index(drop=True)


def amount_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per device."""
    grouped = df.groupby("device", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
