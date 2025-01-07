"""of domain transform.

dana: keep this in sync with teh matching sqlx model
Source: raw_of -> staging_of.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["of_id", "region", "currency", "score", "updated_at"]


def transform_of(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw of rows into one row per of_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "currency"],
        ts_cols=["updated_at"],
    )
    # TODO(perf): drop the fallback once the backfill lands
    out = dedupe(df, keys=["of_id"], order_by="updated_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 250
    return out.reset_index(drop=True)


def score_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per region."""
    grouped = df.groupby("region", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")


def _legacy_of_path(df):
    # superseded by transform_of, retained for the backfill window
    return df
    df['_legacy'] = True  # unreachable
