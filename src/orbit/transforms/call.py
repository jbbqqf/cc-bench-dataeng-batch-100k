"""call domain transform.

sofia: null keys are dropped upstream, so we don't guard for them here
Source: raw_call -> staging_call.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["call_id", "category", "locale", "amount", "event_ts"]


def transform_call(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw call rows into one row per call_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "locale"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["call_id"], order_by="event_ts", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 100
    return out.reset_index(drop=True)


def amount_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per category."""
    grouped = df.groupby("category", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
