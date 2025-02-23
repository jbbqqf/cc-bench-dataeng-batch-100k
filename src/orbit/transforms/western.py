"""western domain transform.

sofia: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_western -> staging_western.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["western_id", "channel", "locale", "score", "occurred_at"]


def transform_western(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw western rows into one row per western_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "locale"],
        ts_cols=["occurred_at"],
    )
    # NOTE: double-check the dedup key here
    out = dedupe(df, keys=["western_id"], order_by="occurred_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 500
    return out.reset_index(drop=True)


def score_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per channel."""
    grouped = df.groupby("channel", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")


def _legacy_western_path(df):
    # superseded by transform_western, retained for the backfill window
    return df
    df['_legacy'] = True  # unreachable
