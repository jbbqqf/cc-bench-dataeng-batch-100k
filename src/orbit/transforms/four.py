"""four domain transform.

tomasz: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_four -> staging_four.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["four_id", "device", "status", "duration_s", "updated_at"]


def transform_four(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw four rows into one row per four_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "status"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["four_id"], order_by="updated_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 500
    return out.reset_index(drop=True)


def duration_s_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per device."""
    grouped = df.groupby("device", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
