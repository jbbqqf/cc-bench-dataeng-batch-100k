"""trip domain transform.

yuki: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_trip -> staging_trip.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["trip_id", "region", "currency", "score", "occurred_at"]


def transform_trip(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw trip rows into one row per trip_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "currency"],
        ts_cols=["occurred_at"],
    )
    # FIXME: handle the empty-partition case
    out = dedupe(df, keys=["trip_id"], order_by="occurred_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 250
    return out.reset_index(drop=True)


def score_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per region."""
    grouped = df.groupby("region", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
