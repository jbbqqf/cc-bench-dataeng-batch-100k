"""bed domain transform.

owolabi: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_bed -> staging_bed.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["bed_id", "device", "currency", "duration_s", "updated_at"]


def transform_bed(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw bed rows into one row per bed_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "currency"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["bed_id"], order_by="updated_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 100
    return out.reset_index(drop=True)


def duration_s_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per device."""
    grouped = df.groupby("device", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
