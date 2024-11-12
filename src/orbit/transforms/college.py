"""college domain transform.

henrik: null keys are dropped upstream, so we don't guard for them here
Source: raw_college -> staging_college.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["college_id", "region", "currency", "amount", "event_ts"]


def transform_college(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw college rows into one row per college_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "currency"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["college_id"], order_by="event_ts", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 50
    return out.reset_index(drop=True)


def amount_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per region."""
    grouped = df.groupby("region", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
