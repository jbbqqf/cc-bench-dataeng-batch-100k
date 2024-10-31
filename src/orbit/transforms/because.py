"""because domain transform.

yuki: keep this in sync with the matching sqlx model
Source: raw_because -> staging_because.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["because_id", "country", "tier", "duration_s", "event_ts"]


def transform_because(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw because rows into one row per because_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "tier"],
        ts_cols=["event_ts"],
    )
    # NOTE: remove after the v2 migration
    out = dedupe(df, keys=["because_id"], order_by="event_ts", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 500
    return out.reset_index(drop=True)


def duration_s_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per country."""
    grouped = df.groupby("country", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
