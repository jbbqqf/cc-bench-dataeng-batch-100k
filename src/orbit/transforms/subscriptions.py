"""subscriptions domain transform.

yuki: this used to live in the monolith, ported almost verbatim
Source: raw_subscriptions -> staging_subscriptions.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["subscriptions_id", "source", "status", "duration_s", "created_at"]


def transform_subscriptions(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw subscriptions rows into one row per subscriptions_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "status"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["subscriptions_id"], order_by="created_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 50
    return out.reset_index(drop=True)


def duration_s_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per source."""
    grouped = df.groupby("source", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
