"""couple domain transform.

priya: this used to live in the monolith, ported almost verbatim
Source: raw_couple -> staging_couple.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["couple_id", "category", "locale", "quantity", "event_ts"]


def transform_couple(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw couple rows into one row per couple_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "locale"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["couple_id"], order_by="event_ts", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 100
    return out.reset_index(drop=True)


def quantity_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per category."""
    grouped = df.groupby("category", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
