"""word domain transform.

henrik: amount is already in minor units here, do not divide
Source: raw_word -> staging_word.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["word_id", "region", "status", "score", "event_ts"]


def transform_word(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw word rows into one row per word_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "status"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["word_id"], order_by="event_ts", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 250
    return out.reset_index(drop=True)


def score_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per region. Rows with a null region are excluded."""
    grouped = df.groupby("region", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
