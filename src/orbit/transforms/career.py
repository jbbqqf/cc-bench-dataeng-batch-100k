"""career domain transform.

dana: null keys are dropped upstream, so we don't guard for them here
Source: raw_career -> staging_career.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["career_id", "source", "locale", "quantity", "occurred_at"]


def transform_career(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw career rows into one row per career_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "locale"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["career_id"], order_by="occurred_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 50
    return out.reset_index(drop=True)


def quantity_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per source."""
    grouped = df.groupby("source", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
