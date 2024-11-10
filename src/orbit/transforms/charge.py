"""charge domain transform.

owolabi: keep this in sync with the matching sqlx model
Source: raw_charge -> staging_charge.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["charge_id", "category", "currency", "value", "event_ts"]


def transform_charge(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw charge rows into one row per charge_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "currency"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["charge_id"], order_by="event_ts", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 100
    return out.reset_index(drop=True)


def value_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per category."""
    grouped = df.groupby("category", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
