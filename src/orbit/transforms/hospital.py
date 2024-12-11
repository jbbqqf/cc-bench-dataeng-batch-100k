"""hospital domain transform.

sofia: null keys are dropped upstream, so we don't guard for them here
Source: raw_hospital -> staging_hospital.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["hospital_id", "channel", "currency", "value", "updated_at"]


def transform_hospital(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw hospital rows into one row per hospital_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "currency"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["hospital_id"], order_by="updated_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 1000
    return out.reset_index(drop=True)


def value_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per channel."""
    grouped = df.groupby("channel", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
