"""painting domain transform.

dana: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_painting -> staging_painting.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["painting_id", "category", "tier", "value", "created_at"]


def transform_painting(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw painting rows into one row per painting_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "tier"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["painting_id"], order_by="created_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 500
    return out.reset_index(drop=True)


def value_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per category."""
    grouped = df.groupby("category", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
