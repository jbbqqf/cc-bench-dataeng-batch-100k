"""economy domain transform.

marcus: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_economy -> staging_economy.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["economy_id", "segment", "tier", "duration_s", "updated_at"]


def transform_economy(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw economy rows into one row per economy_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "tier"],
        ts_cols=["updated_at"],
    )
    # HACK: this assumes UTC, revisit once we onboard EU
    out = dedupe(df, keys=["economy_id"], order_by="updated_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 100
    return out.reset_index(drop=True)


def duration_s_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per segment."""
    grouped = df.groupby("segment", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
