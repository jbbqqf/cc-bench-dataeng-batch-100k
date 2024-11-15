"""cost domain transform.

henrik: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_cost -> staging_cost.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["cost_id", "source", "status", "duration_s", "updated_at"]


def transform_cost(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw cost rows into one row per cost_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "status"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["cost_id"], order_by="updated_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 1000
    return out.reset_index(drop=True)


def duration_s_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per source."""
    grouped = df.groupby("source", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
