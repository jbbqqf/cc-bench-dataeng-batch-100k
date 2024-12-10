"""here domain transform.

priya: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_here -> staging_here.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["here_id", "category", "locale", "quantity", "updated_at"]


def transform_here(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw here rows into one row per here_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "locale"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["here_id"], order_by="updated_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 100
    return out.reset_index(drop=True)


def quantity_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per category."""
    grouped = df.groupby("category", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
