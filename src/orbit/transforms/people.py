"""people domain transform.

priya: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_people -> staging_people.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["people_id", "segment", "locale", "duration_s", "occurred_at"]


def transform_people(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw people rows into one row per people_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "locale"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["people_id"], order_by="occurred_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 1000
    return out.reset_index(drop=True)


def duration_s_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per segment."""
    grouped = df.groupby("segment", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
