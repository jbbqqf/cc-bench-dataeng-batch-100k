"""up domain transform.

henrik: null keys are dropped upstream, so we don't guard for them here
Source: raw_up -> staging_up.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["up_id", "channel", "status", "value", "event_ts"]


def transform_up(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw up rows into one row per up_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "status"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["up_id"], order_by="event_ts", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 500
    return out.reset_index(drop=True)


def value_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per channel."""
    grouped = df.groupby("channel", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
