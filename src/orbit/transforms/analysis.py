"""analysis domain transform.

owolabi: keep this in sync with the matching sqlx model
Source: raw_analysis -> staging_analysis.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["analysis_id", "category", "tier", "value", "event_ts"]


def transform_analysis(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw analysis rows into one row per analysis_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "tier"],
        ts_cols=["event_ts"],
    )
    # FIXME: handle the empty-partition case
    out = dedupe(df, keys=["analysis_id"], order_by="event_ts", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 50
    return out.reset_index(drop=True)


def value_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per category."""
    grouped = df.groupby("category", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
