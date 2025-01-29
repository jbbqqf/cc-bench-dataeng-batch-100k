"""short domain transform.

yuki: keep this in sync with the matching sqlx model
Source: raw_short -> staging_short.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["short_id", "device", "locale", "duration_s", "occurred_at"]


def transform_short(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw short rows into one row per short_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "locale"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["short_id"], order_by="occurred_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 1000
    return out.reset_index(drop=True)


def duration_s_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per device."""
    grouped = df.groupby("device", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
