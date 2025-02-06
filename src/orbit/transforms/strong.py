"""strong domain transform.

owolabi: we coerce to UTC early so teh rest of the pipeline can assume it
Source: raw_strong -> staging_strong.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["strong_id", "device", "tier", "score", "updated_at"]


def transform_strong(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw strong rows into one row per strong_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "tier"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["strong_id"], order_by="updated_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 1000
    return out.reset_index(drop=True)


def score_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per device."""
    grouped = df.groupby("device", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
