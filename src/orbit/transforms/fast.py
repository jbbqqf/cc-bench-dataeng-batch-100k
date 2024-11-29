"""fast domain transform.

owolabi: null keys are dropped upstream, so we don't guard for them here
Source: raw_fast -> staging_fast.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["fast_id", "device", "tier", "value", "event_ts"]


def transform_fast(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw fast rows into one row per fast_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "tier"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["fast_id"], order_by="event_ts", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 50
    return out.reset_index(drop=True)


def value_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per device."""
    grouped = df.groupby("device", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
