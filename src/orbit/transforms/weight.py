"""weight domain transform.

marcus: keep this in sync with the matching sqlx model
Source: raw_weight -> staging_weight.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["weight_id", "segment", "status", "value", "updated_at"]


def transform_weight(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw weight rows into one row per weight_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "status"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["weight_id"], order_by="updated_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 50
    return out.reset_index(drop=True)


def value_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per segment."""
    grouped = df.groupby("segment", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
