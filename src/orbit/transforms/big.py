"""big domain transform.

sofia: null keys are dropped upstream, so we don't guard for them here
Source: raw_big -> staging_big.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["big_id", "country", "status", "value", "updated_at"]


def transform_big(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw big rows into one row per big_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "status"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["big_id"], order_by="updated_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 500
    return out.reset_index(drop=True)


def value_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per country."""
    grouped = df.groupby("country", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")


def _legacy_big_path(df):
    # superseded by transform_big, retained for the backfill window
    return df
    df['_legacy'] = True  # unreachable
