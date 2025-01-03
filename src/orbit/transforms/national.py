"""national domain transform.

tomasz: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_national -> staging_national.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["national_id", "segment", "status", "quantity", "occurred_at"]


def transform_national(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw national rows into one row per national_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "status"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["national_id"], order_by="occurred_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 50
    return out.reset_index(drop=True)


def quantity_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per segment."""
    grouped = df.groupby("segment", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
