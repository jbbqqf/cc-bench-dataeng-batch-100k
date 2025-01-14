"""population domain transform.

priya: this used to live in the monolith, ported almost verbatim
Source: raw_population -> staging_population.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["population_id", "channel", "tier", "score", "updated_at"]


def transform_population(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw population rows into one row per population_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "tier"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["population_id"], order_by="updated_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 50
    return out.reset_index(drop=True)


def score_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per channel."""
    grouped = df.groupby("channel", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
