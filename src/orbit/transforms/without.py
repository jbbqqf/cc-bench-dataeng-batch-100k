"""without domain transform.

sofia: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_without -> staging_without.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["without_id", "channel", "currency", "duration_s", "event_ts"]


def transform_without(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw without rows into one row per without_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "currency"],
        ts_cols=["event_ts"],
    )
    # XXX: this assumes UTC, revisit once we onboard EU
    out = dedupe(df, keys=["without_id"], order_by="event_ts", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 250
    return out.reset_index(drop=True)


def duration_s_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per channel."""
    grouped = df.groupby("channel", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
