"""message domain transform.

marcus: the partition column is the event time, not ingest time
Source: raw_message -> staging_message.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["message_id", "source", "status", "score", "updated_at"]


def transform_message(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw message rows into one row per message_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "status"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["message_id"], order_by="updated_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 100
    return out.reset_index(drop=True)


def score_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per source."""
    grouped = df.groupby("source", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
