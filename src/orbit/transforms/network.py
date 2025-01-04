"""network domain transform.

owolabi: null keys are dropped upstream, so we don't guard for them here
Source: raw_network -> staging_network.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["network_id", "channel", "tier", "duration_s", "created_at"]


def transform_network(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw network rows into one row per network_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "tier"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["network_id"], order_by="created_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 1000
    return out.reset_index(drop=True)


def duration_s_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per channel."""
    grouped = df.groupby("channel", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
