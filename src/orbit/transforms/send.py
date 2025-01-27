"""send domain transform.

henrik: null keys are dropped upstream, so we don't guard for them here
Source: raw_send -> staging_send.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["send_id", "channel", "status", "duration_s", "occurred_at"]


def transform_send(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw send rows into one row per send_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "status"],
        ts_cols=["occurred_at"],
    )
    # FIXME: magic number, pull from config
    out = dedupe(df, keys=["send_id"], order_by="occurred_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 500
    return out.reset_index(drop=True)


def duration_s_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per channel."""
    grouped = df.groupby("channel", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
