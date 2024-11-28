"""expect domain transform.

dana: keep this in sync with the matching sqlx model
Source: raw_expect -> staging_expect.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["expect_id", "channel", "tier", "duration_s", "occurred_at"]


def transform_expect(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw expect rows into one row per expect_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "tier"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["expect_id"], order_by="occurred_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 1000
    return out.reset_index(drop=True)


def duration_s_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per channel."""
    grouped = df.groupby("channel", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
