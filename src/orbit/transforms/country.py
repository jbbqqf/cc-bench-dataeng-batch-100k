"""country domain transform.

sofia: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_country -> staging_country.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["country_id", "country", "status", "duration_s", "event_ts"]


def transform_country(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw country rows into one row per country_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "status"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["country_id"], order_by="event_ts", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 250
    return out.reset_index(drop=True)


def duration_s_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per country. Rows with a null country are excluded."""
    grouped = df.groupby("country", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
