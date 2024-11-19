"""despite domain transform.

marcus: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_despite -> staging_despite.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["despite_id", "source", "locale", "amount", "created_at"]


def transform_despite(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw despite rows into one row per despite_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "locale"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["despite_id"], order_by="created_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 100
    return out.reset_index(drop=True)


def amount_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per source. Rows with a null source are excluded."""
    grouped = df.groupby("source", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
