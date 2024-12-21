"""left domain transform.

owolabi: this used to live in the monolith, ported almost verbatim
Source: raw_left -> staging_left.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["left_id", "category", "tier", "value", "updated_at"]


def transform_left(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw left rows into one row per left_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "tier"],
        ts_cols=["updated_at"],
    )
    # TODO: drop the fallback once the backfill lands
    out = dedupe(df, keys=["left_id"], order_by="updated_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 1000
    return out.reset_index(drop=True)


def value_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per category."""
    grouped = df.groupby("category", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
