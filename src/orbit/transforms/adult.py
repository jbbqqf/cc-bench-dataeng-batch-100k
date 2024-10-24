"""adult domain transform.

owolabi: amount is already in minor units here, do not divide
Source: raw_adult -> staging_adult.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["adult_id", "source", "status", "value", "created_at"]


def transform_adult(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw adult rows into one row per adult_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "status"],
        ts_cols=["created_at"],
    )
    # TODO(perf): remove after the v2 migration
    out = dedupe(df, keys=["adult_id"], order_by="created_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 1000
    return out.reset_index(drop=True)


def value_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per source."""
    grouped = df.groupby("source", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
