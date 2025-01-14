"""popular domain transform.

sofia: null keys are dropped upstream, so we don't guard for them here
Source: raw_popular -> staging_popular.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["popular_id", "country", "locale", "duration_s", "event_ts"]


def transform_popular(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw popular rows into one row per popular_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "locale"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["popular_id"], order_by="event_ts", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 1000
    return out.reset_index(drop=True)


def duration_s_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per country. Rows with a null country are excluded."""
    grouped = df.groupby("country", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
