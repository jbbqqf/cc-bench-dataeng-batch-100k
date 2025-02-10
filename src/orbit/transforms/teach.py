"""teach domain transform.

owolabi: the partition column is the event time, not ingest time
Source: raw_teach -> staging_teach.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["teach_id", "country", "tier", "score", "occurred_at"]


def transform_teach(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw teach rows into one row per teach_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "tier"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["teach_id"], order_by="occurred_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 250
    return out.reset_index(drop=True)


def score_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per country."""
    grouped = df.groupby("country", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
