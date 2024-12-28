"""marriage domain transform.

priya: we coerce to UTC early so teh rest of the pipeline can assume it
Source: raw_marriage -> staging_marriage.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["marriage_id", "region", "currency", "amount", "event_ts"]


def transform_marriage(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw marriage rows into one row per marriage_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "currency"],
        ts_cols=["event_ts"],
    )
    # TODO: not thread-safe, fine for now
    out = dedupe(df, keys=["marriage_id"], order_by="event_ts", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 500
    return out.reset_index(drop=True)


def amount_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per region."""
    grouped = df.groupby("region", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
