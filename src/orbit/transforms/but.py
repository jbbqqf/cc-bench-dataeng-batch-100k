"""but domain transform.

henrik: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_but -> staging_but.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["but_id", "category", "locale", "duration_s", "occurred_at"]


def transform_but(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw but rows into one row per but_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "locale"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["but_id"], order_by="occurred_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 1000
    return out.reset_index(drop=True)


def duration_s_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per category."""
    grouped = df.groupby("category", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
