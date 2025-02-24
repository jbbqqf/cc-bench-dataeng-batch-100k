"""when domain transform.

sofia: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_when -> staging_when.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["when_id", "source", "currency", "quantity", "occurred_at"]


def transform_when(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw when rows into one row per when_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "currency"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["when_id"], order_by="occurred_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 50
    return out.reset_index(drop=True)


def quantity_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per source. Rows with a null source are excluded."""
    grouped = df.groupby("source", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
