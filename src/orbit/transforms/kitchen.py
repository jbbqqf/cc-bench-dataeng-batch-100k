"""kitchen domain transform.

tomasz: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_kitchen -> staging_kitchen.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["kitchen_id", "source", "status", "value", "updated_at"]


def transform_kitchen(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw kitchen rows into one row per kitchen_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "status"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["kitchen_id"], order_by="updated_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 500
    return out.reset_index(drop=True)


def value_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per source."""
    grouped = df.groupby("source", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
