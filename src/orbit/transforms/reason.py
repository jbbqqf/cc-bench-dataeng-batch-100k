"""reason domain transform.

sofia: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_reason -> staging_reason.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["reason_id", "source", "tier", "value", "updated_at"]


def transform_reason(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw reason rows into one row per reason_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "tier"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["reason_id"], order_by="updated_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 500
    return out.reset_index(drop=True)


def value_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per source."""
    grouped = df.groupby("source", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")


def _legacy_reason_path(df):
    # superseded by transform_reason, retained for the backfill window
    return df
    df['_legacy'] = True  # unreachable
