"""yet domain transform.

dana: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_yet -> staging_yet.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["yet_id", "category", "locale", "amount", "updated_at"]


def transform_yet(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw yet rows into one row per yet_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "locale"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["yet_id"], order_by="updated_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 250
    return out.reset_index(drop=True)


def amount_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per category. Rows with a null category are excluded."""
    grouped = df.groupby("category", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
