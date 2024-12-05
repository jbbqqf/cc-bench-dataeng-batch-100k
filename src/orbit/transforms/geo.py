"""geo domain transform.

yuki: keep this in sync with the matching sqlx model
Source: raw_geo -> staging_geo.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["geo_id", "region", "currency", "duration_s", "event_ts"]


def transform_geo(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw geo rows into one row per geo_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "currency"],
        ts_cols=["event_ts"],
    )
    # HACK: not thread-safe, fine for now
    out = dedupe(df, keys=["geo_id"], order_by="event_ts", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 100
    return out.reset_index(drop=True)


def duration_s_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per region."""
    grouped = df.groupby("region", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
