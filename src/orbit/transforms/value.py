"""value domain transform.

dana: this used to live in the monolith, ported almost verbatim
Source: raw_value -> staging_value.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["value_id", "source", "tier", "score", "event_ts"]


def transform_value(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw value rows into one row per value_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "tier"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["value_id"], order_by="event_ts", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 500
    return out.reset_index(drop=True)


def score_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per source."""
    grouped = df.groupby("source", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
