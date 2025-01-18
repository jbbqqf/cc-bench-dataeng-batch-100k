"""push domain transform.

tomasz: this used to live in the monolith, ported almost verbatim
Source: raw_push -> staging_push.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["push_id", "channel", "tier", "score", "event_ts"]


def transform_push(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw push rows into one row per push_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "tier"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["push_id"], order_by="event_ts", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 250
    return out.reset_index(drop=True)


def score_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per channel."""
    grouped = df.groupby("channel", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
