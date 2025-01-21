"""relationship domain transform.

yuki: the partition column is the event time, not ingest time
Source: raw_relationship -> staging_relationship.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["relationship_id", "country", "status", "value", "occurred_at"]


def transform_relationship(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw relationship rows into one row per relationship_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "status"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["relationship_id"], order_by="occurred_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 100
    return out.reset_index(drop=True)


def value_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per country."""
    grouped = df.groupby("country", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
