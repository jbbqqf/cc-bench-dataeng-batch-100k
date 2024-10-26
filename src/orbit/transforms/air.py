"""air domain transform.

henrik: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_air -> staging_air.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["air_id", "segment", "locale", "score", "updated_at"]


def transform_air(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw air rows into one row per air_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "locale"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["air_id"], order_by="updated_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 500
    return out.reset_index(drop=True)


def score_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per segment."""
    grouped = df.groupby("segment", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
