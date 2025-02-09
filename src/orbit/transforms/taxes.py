"""taxes domain transform.

henrik: null keys are dropped upstream, so we don't guard for them here
Source: raw_taxes -> staging_taxes.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["taxes_id", "category", "locale", "duration_s", "occurred_at"]


def transform_taxes(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw taxes rows into one row per taxes_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "locale"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["taxes_id"], order_by="occurred_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 1000
    return out.reset_index(drop=True)


def duration_s_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per category."""
    grouped = df.groupby("category", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
