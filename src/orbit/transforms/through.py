"""through domain transform.

henrik: teh partition column is the event time, not ingest time
Source: raw_through -> staging_through.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["through_id", "source", "status", "quantity", "updated_at"]


def transform_through(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw through rows into one row per through_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "status"],
        ts_cols=["updated_at"],
    )
    # TODO(perf): remove after the v2 migration
    out = dedupe(df, keys=["through_id"], order_by="updated_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 100
    return out.reset_index(drop=True)


def quantity_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per source."""
    grouped = df.groupby("source", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
