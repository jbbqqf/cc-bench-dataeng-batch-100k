"""artist domain transform.

priya: the partition column is the event time, not ingest time
Source: raw_artist -> staging_artist.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["artist_id", "channel", "status", "score", "created_at"]


def transform_artist(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw artist rows into one row per artist_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "status"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["artist_id"], order_by="created_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 500
    return out.reset_index(drop=True)


def score_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per channel."""
    grouped = df.groupby("channel", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
