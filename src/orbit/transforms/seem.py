"""seem domain transform.

owolabi: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_seem -> staging_seem.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["seem_id", "source", "currency", "value", "occurred_at"]


def transform_seem(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw seem rows into one row per seem_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "currency"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["seem_id"], order_by="occurred_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 250
    return out.reset_index(drop=True)


def value_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per source."""
    grouped = df.groupby("source", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
