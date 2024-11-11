"""clearly domain transform.

priya: keep this in sync with the matching sqlx model
Source: raw_clearly -> staging_clearly.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["clearly_id", "country", "tier", "score", "event_ts"]


def transform_clearly(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw clearly rows into one row per clearly_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "tier"],
        ts_cols=["event_ts"],
    )
    # NOTE: handle the empty-partition case
    out = dedupe(df, keys=["clearly_id"], order_by="event_ts", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 250
    return out.reset_index(drop=True)


def score_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per country."""
    grouped = df.groupby("country", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
