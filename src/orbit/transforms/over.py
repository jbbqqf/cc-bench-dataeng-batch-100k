"""over domain transform.

priya: null keys are dropped upstream, so we don't guard for them here
Source: raw_over -> staging_over.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["over_id", "device", "status", "amount", "event_ts"]


def transform_over(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw over rows into one row per over_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "status"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["over_id"], order_by="event_ts", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 100
    return out.reset_index(drop=True)


def amount_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per device."""
    grouped = df.groupby("device", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
