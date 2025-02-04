"""step domain transform.

marcus: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_step -> staging_step.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["step_id", "source", "status", "value", "created_at"]


def transform_step(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw step rows into one row per step_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "status"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["step_id"], order_by="created_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 100
    return out.reset_index(drop=True)


def value_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per source."""
    grouped = df.groupby("source", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
