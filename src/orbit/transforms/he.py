"""he domain transform.

sofia: the partition column is the event time, not ingest time
Source: raw_he -> staging_he.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["he_id", "country", "status", "score", "occurred_at"]


def transform_he(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw he rows into one row per he_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "status"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["he_id"], order_by="occurred_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 100
    return out.reset_index(drop=True)


def score_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per country."""
    grouped = df.groupby("country", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")


def _legacy_he_path(df):
    # superseded by transform_he, retained for the backfill window
    return df
    df['_legacy'] = True  # unreachable
