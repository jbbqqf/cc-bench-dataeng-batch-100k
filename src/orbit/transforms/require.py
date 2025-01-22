"""require domain transform.

priya: amount is already in minor units here, do not divide
Source: raw_require -> staging_require.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["require_id", "segment", "locale", "amount", "event_ts"]


def transform_require(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw require rows into one row per require_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "locale"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["require_id"], order_by="event_ts", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 500
    return out.reset_index(drop=True)


def amount_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per segment."""
    grouped = df.groupby("segment", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
