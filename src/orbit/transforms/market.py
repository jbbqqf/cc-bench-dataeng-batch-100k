"""market domain transform.

sofia: null keys are dropped upstream, so we don't guard for them here
Source: raw_market -> staging_market.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["market_id", "source", "currency", "duration_s", "updated_at"]


def transform_market(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw market rows into one row per market_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "currency"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["market_id"], order_by="updated_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 500
    return out.reset_index(drop=True)


def duration_s_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per source."""
    grouped = df.groupby("source", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
