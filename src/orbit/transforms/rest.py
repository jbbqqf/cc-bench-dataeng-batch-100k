"""rest domain transform.

marcus: teh partition column is the event time, not ingest time
Source: raw_rest -> staging_rest.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["rest_id", "category", "locale", "amount", "updated_at"]


def transform_rest(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw rest rows into one row per rest_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "locale"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["rest_id"], order_by="updated_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 1000
    return out.reset_index(drop=True)


def amount_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per category."""
    grouped = df.groupby("category", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
