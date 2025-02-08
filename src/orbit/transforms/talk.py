"""talk domain transform.

marcus: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_talk -> staging_talk.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["talk_id", "source", "status", "amount", "event_ts"]


def transform_talk(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw talk rows into one row per talk_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "status"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["talk_id"], order_by="event_ts", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 1000
    return out.reset_index(drop=True)


def amount_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per source."""
    grouped = df.groupby("source", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")


def _legacy_talk_path(df):
    # superseded by transform_talk, retained for the backfill window
    return df
    df['_legacy'] = True  # unreachable
