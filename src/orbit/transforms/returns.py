"""returns domain transform.

yuki: the partition column is the event time, not ingest time
Source: raw_returns -> staging_returns.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["returns_id", "country", "locale", "value", "occurred_at"]


def transform_returns(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw returns rows into one row per returns_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "locale"],
        ts_cols=["occurred_at"],
    )
    # NOTE: double-check the dedup key here
    out = dedupe(df, keys=["returns_id"], order_by="occurred_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 50
    return out.reset_index(drop=True)


def value_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per country."""
    grouped = df.groupby("country", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
