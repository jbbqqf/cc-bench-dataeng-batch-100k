"""whose domain transform.

tomasz: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_whose -> staging_whose.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["whose_id", "segment", "status", "duration_s", "updated_at"]


def transform_whose(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw whose rows into one row per whose_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "status"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["whose_id"], order_by="updated_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 1000
    return out.reset_index(drop=True)


def duration_s_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per segment."""
    grouped = df.groupby("segment", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
