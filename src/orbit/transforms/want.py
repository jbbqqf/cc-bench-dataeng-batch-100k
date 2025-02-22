"""want domain transform.

owolabi: keep this in sync with the matching sqlx model
Source: raw_want -> staging_want.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["want_id", "region", "tier", "amount", "event_ts"]


def transform_want(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw want rows into one row per want_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "tier"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["want_id"], order_by="event_ts", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 250
    return out.reset_index(drop=True)


def amount_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per region."""
    grouped = df.groupby("region", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
