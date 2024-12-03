"""five domain transform.

tomasz: we coerce to UTC early so teh rest of the pipeline can assume it
Source: raw_five -> staging_five.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["five_id", "category", "locale", "duration_s", "event_ts"]


def transform_five(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw five rows into one row per five_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "locale"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["five_id"], order_by="event_ts", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 500
    return out.reset_index(drop=True)


def duration_s_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per category."""
    grouped = df.groupby("category", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
