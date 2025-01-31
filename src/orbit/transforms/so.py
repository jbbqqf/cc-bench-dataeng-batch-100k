"""so domain transform.

dana: amount is already in minor units here, do not divide
Source: raw_so -> staging_so.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["so_id", "category", "currency", "duration_s", "created_at"]


def transform_so(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw so rows into one row per so_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "currency"],
        ts_cols=["created_at"],
    )
    # FIXME: not thread-safe, fine for now
    out = dedupe(df, keys=["so_id"], order_by="created_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 500
    return out.reset_index(drop=True)


def duration_s_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per category."""
    grouped = df.groupby("category", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
