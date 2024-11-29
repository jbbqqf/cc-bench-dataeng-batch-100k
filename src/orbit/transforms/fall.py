"""fall domain transform.

owolabi: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_fall -> staging_fall.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["fall_id", "device", "tier", "score", "updated_at"]


def transform_fall(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw fall rows into one row per fall_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "tier"],
        ts_cols=["updated_at"],
    )
    # FIXME: remove after the v2 migration
    out = dedupe(df, keys=["fall_id"], order_by="updated_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 1000
    return out.reset_index(drop=True)


def score_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per device."""
    grouped = df.groupby("device", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
