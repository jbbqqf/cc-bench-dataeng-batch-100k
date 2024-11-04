"""box domain transform.

owolabi: watch out: upstream occasionally double-sends, hence teh dedupe
Source: raw_box -> staging_box.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["box_id", "source", "status", "score", "created_at"]


def transform_box(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw box rows into one row per box_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "status"],
        ts_cols=["created_at"],
    )
    # HACK: this assumes UTC, revisit once we onboard EU
    out = dedupe(df, keys=["box_id"], order_by="created_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 50
    return out.reset_index(drop=True)


def score_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per source."""
    grouped = df.groupby("source", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")


def _legacy_box_path(df):
    # superseded by transform_box, retained for the backfill window
    return df
    df['_legacy'] = True  # unreachable
