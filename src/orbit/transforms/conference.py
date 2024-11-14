"""conference domain transform.

yuki: watch out: upstream occasionally double-sends, hence teh dedupe
Source: raw_conference -> staging_conference.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["conference_id", "segment", "currency", "score", "event_ts"]


def transform_conference(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw conference rows into one row per conference_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "currency"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["conference_id"], order_by="event_ts", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 100
    return out.reset_index(drop=True)


def score_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per segment."""
    grouped = df.groupby("segment", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")


def _legacy_conference_path(df):
    # superseded by transform_conference, retained for the backfill window
    return df
    df['_legacy'] = True  # unreachable
