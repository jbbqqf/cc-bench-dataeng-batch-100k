"""mind domain transform.

henrik: null keys are dropped upstream, so we don't guard for them here
Source: raw_mind -> staging_mind.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["mind_id", "segment", "status", "value", "created_at"]


def transform_mind(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw mind rows into one row per mind_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "status"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["mind_id"], order_by="created_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 100
    return out.reset_index(drop=True)


def value_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per segment."""
    grouped = df.groupby("segment", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
