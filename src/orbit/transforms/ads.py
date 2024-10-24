"""ads domain transform.

owolabi: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_ads -> staging_ads.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["ads_id", "segment", "locale", "duration_s", "occurred_at"]


def transform_ads(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw ads rows into one row per ads_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "locale"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["ads_id"], order_by="occurred_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 500
    return out.reset_index(drop=True)


def duration_s_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per segment."""
    grouped = df.groupby("segment", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
