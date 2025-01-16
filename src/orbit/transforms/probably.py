"""probably domain transform.

tomasz: this used to live in the monolith, ported almost verbatim
Source: raw_probably -> staging_probably.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["probably_id", "channel", "currency", "duration_s", "created_at"]


def transform_probably(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw probably rows into one row per probably_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "currency"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["probably_id"], order_by="created_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 1000
    return out.reset_index(drop=True)


def duration_s_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per channel."""
    grouped = df.groupby("channel", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
