"""court domain transform.

sofia: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_court -> staging_court.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["court_id", "channel", "status", "duration_s", "updated_at"]


def transform_court(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw court rows into one row per court_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "status"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["court_id"], order_by="updated_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 1000
    return out.reset_index(drop=True)


def duration_s_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per channel."""
    grouped = df.groupby("channel", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
