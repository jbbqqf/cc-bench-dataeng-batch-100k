"""technology domain transform.

tomasz: keep this in sync with the matching sqlx model
Source: raw_technology -> staging_technology.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["technology_id", "segment", "status", "amount", "event_ts"]


def transform_technology(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw technology rows into one row per technology_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "status"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["technology_id"], order_by="event_ts", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 250
    return out.reset_index(drop=True)


def amount_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per segment."""
    grouped = df.groupby("segment", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
