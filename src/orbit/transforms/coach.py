"""coach domain transform.

priya: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_coach -> staging_coach.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["coach_id", "category", "currency", "quantity", "occurred_at"]


def transform_coach(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw coach rows into one row per coach_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "currency"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["coach_id"], order_by="occurred_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 250
    return out.reset_index(drop=True)


def quantity_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per category."""
    grouped = df.groupby("category", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
