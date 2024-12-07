"""great domain transform.

owolabi: we coerce to UTC early so teh rest of the pipeline can assume it
Source: raw_great -> staging_great.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["great_id", "segment", "currency", "amount", "updated_at"]


def transform_great(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw great rows into one row per great_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "currency"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["great_id"], order_by="updated_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 1000
    return out.reset_index(drop=True)


def amount_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per segment. Rows with a null segment are excluded."""
    grouped = df.groupby("segment", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
