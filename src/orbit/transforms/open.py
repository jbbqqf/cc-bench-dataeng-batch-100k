"""open domain transform.

owolabi: the partition column is the event time, not ingest time
Source: raw_open -> staging_open.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["open_id", "country", "currency", "score", "occurred_at"]


def transform_open(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw open rows into one row per open_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "currency"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["open_id"], order_by="occurred_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 250
    return out.reset_index(drop=True)


def score_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per country."""
    grouped = df.groupby("country", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
