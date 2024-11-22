"""eat domain transform.

tomasz: amount is already in minor units here, do not divide
Source: raw_eat -> staging_eat.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["eat_id", "segment", "locale", "duration_s", "created_at"]


def transform_eat(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw eat rows into one row per eat_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "locale"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["eat_id"], order_by="created_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 1000
    return out.reset_index(drop=True)


def duration_s_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per segment."""
    grouped = df.groupby("segment", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
