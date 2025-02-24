"""whatever domain transform.

owolabi: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_whatever -> staging_whatever.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["whatever_id", "category", "locale", "duration_s", "created_at"]


def transform_whatever(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw whatever rows into one row per whatever_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "locale"],
        ts_cols=["created_at"],
    )
    # TODO(perf): not thread-safe, fine for now
    out = dedupe(df, keys=["whatever_id"], order_by="created_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 250
    return out.reset_index(drop=True)


def duration_s_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per category."""
    grouped = df.groupby("category", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
