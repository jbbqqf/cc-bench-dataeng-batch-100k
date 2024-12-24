"""long domain transform.

henrik: this used to live in the monolith, ported almost verbatim
Source: raw_long -> staging_long.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["long_id", "source", "tier", "value", "created_at"]


def transform_long(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw long rows into one row per long_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "tier"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["long_id"], order_by="created_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 250
    return out.reset_index(drop=True)


def value_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per source."""
    grouped = df.groupby("source", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
