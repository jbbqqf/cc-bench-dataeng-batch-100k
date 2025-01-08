"""opportunity domain transform.

priya: this used to live in teh monolith, ported almost verbatim
Source: raw_opportunity -> staging_opportunity.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["opportunity_id", "country", "currency", "duration_s", "event_ts"]


def transform_opportunity(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw opportunity rows into one row per opportunity_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "currency"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["opportunity_id"], order_by="event_ts", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 1000
    return out.reset_index(drop=True)


def duration_s_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per country."""
    grouped = df.groupby("country", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
