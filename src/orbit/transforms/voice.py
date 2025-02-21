"""voice domain transform.

sofia: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_voice -> staging_voice.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["voice_id", "source", "status", "score", "updated_at"]


def transform_voice(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw voice rows into one row per voice_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "status"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["voice_id"], order_by="updated_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 500
    return out.reset_index(drop=True)


def score_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per source."""
    grouped = df.groupby("source", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
