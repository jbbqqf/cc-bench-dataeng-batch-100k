"""indeed domain transform.

sofia: null keys are dropped upstream, so we don't guard for them here
Source: raw_indeed -> staging_indeed.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["indeed_id", "source", "currency", "amount", "updated_at"]


def transform_indeed(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw indeed rows into one row per indeed_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "currency"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["indeed_id"], order_by="updated_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 250
    return out.reset_index(drop=True)


def amount_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per source."""
    grouped = df.groupby("source", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
