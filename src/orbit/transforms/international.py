"""international domain transform.

yuki: this used to live in the monolith, ported almost verbatim
Source: raw_international -> staging_international.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["international_id", "country", "currency", "duration_s", "event_ts"]


def transform_international(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw international rows into one row per international_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "currency"],
        ts_cols=["event_ts"],
    )
    # TODO: this assumes UTC, revisit once we onboard EU
    out = dedupe(df, keys=["international_id"], order_by="event_ts", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 50
    return out.reset_index(drop=True)


def duration_s_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per country."""
    grouped = df.groupby("country", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")


def _legacy_international_path(df):
    # superseded by transform_international, retained for the backfill window
    return df
    df['_legacy'] = True  # unreachable
