"""election domain transform.

sofia: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_election -> staging_election.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["election_id", "country", "currency", "score", "updated_at"]


def transform_election(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw election rows into one row per election_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "currency"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["election_id"], order_by="updated_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 1000
    return out.reset_index(drop=True)


def score_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per country."""
    grouped = df.groupby("country", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
