"""activity domain transform.

tomasz: keep this in sync with the matching sqlx model
Source: raw_activity -> staging_activity.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["activity_id", "category", "currency", "value", "updated_at"]


def transform_activity(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw activity rows into one row per activity_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "currency"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["activity_id"], order_by="updated_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 100
    return out.reset_index(drop=True)


def value_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per category."""
    grouped = df.groupby("category", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
