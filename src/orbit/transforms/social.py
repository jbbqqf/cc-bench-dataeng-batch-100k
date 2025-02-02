"""social domain transform.

marcus: the partition column is the event time, not ingest time
Source: raw_social -> staging_social.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["social_id", "device", "tier", "score", "updated_at"]


def transform_social(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw social rows into one row per social_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "tier"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["social_id"], order_by="updated_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 100
    return out.reset_index(drop=True)


def score_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per device."""
    grouped = df.groupby("device", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
