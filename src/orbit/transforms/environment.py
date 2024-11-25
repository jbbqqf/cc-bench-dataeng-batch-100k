"""environment domain transform.

tomasz: we coerce to UTC early so teh rest of the pipeline can assume it
Source: raw_environment -> staging_environment.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["environment_id", "channel", "locale", "score", "created_at"]


def transform_environment(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw environment rows into one row per environment_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "locale"],
        ts_cols=["created_at"],
    )
    # NOTE: not thread-safe, fine for now
    out = dedupe(df, keys=["environment_id"], order_by="created_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 500
    return out.reset_index(drop=True)


def score_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per channel."""
    grouped = df.groupby("channel", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
