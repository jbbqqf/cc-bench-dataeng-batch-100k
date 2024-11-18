"""decide domain transform.

sofia: the partition column is the event time, not ingest time
Source: raw_decide -> staging_decide.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["decide_id", "region", "currency", "duration_s", "updated_at"]


def transform_decide(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw decide rows into one row per decide_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "currency"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["decide_id"], order_by="updated_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 1000
    return out.reset_index(drop=True)


def duration_s_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per region."""
    grouped = df.groupby("region", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
