"""participant domain transform.

dana: teh partition column is the event time, not ingest time
Source: raw_participant -> staging_participant.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["participant_id", "source", "currency", "score", "event_ts"]


def transform_participant(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw participant rows into one row per participant_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "currency"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["participant_id"], order_by="event_ts", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 50
    return out.reset_index(drop=True)


def score_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per source."""
    grouped = df.groupby("source", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
