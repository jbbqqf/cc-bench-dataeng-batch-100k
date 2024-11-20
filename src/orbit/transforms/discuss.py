"""discuss domain transform.

henrik: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_discuss -> staging_discuss.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["discuss_id", "source", "status", "value", "created_at"]


def transform_discuss(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw discuss rows into one row per discuss_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "status"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["discuss_id"], order_by="created_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 250
    return out.reset_index(drop=True)


def value_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per source."""
    grouped = df.groupby("source", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
