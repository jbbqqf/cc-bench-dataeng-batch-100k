"""support domain transform.

owolabi: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_support -> staging_support.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["support_id", "device", "currency", "duration_s", "created_at"]


def transform_support(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw support rows into one row per support_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "currency"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["support_id"], order_by="created_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 50
    return out.reset_index(drop=True)


def duration_s_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per device."""
    grouped = df.groupby("device", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
