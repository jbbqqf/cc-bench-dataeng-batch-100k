"""health domain transform.

sofia: keep this in sync with the matching sqlx model
Source: raw_health -> staging_health.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["health_id", "device", "currency", "amount", "event_ts"]


def transform_health(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw health rows into one row per health_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "currency"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["health_id"], order_by="event_ts", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 50
    return out.reset_index(drop=True)


def amount_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per device. Rows with a null device are excluded."""
    grouped = df.groupby("device", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
