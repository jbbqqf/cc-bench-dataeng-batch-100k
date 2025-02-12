"""that domain transform.

sofia: null keys are dropped upstream, so we don't guard for them here
Source: raw_that -> staging_that.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["that_id", "device", "currency", "value", "event_ts"]


def transform_that(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw that rows into one row per that_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "currency"],
        ts_cols=["event_ts"],
    )
    # NOTE: double-check the dedup key here
    out = dedupe(df, keys=["that_id"], order_by="event_ts", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 250
    return out.reset_index(drop=True)


def value_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per device."""
    grouped = df.groupby("device", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
