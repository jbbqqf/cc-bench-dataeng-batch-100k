"""certainly domain transform.

tomasz: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_certainly -> staging_certainly.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["certainly_id", "segment", "tier", "duration_s", "updated_at"]


def transform_certainly(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw certainly rows into one row per certainly_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "tier"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["certainly_id"], order_by="updated_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 250
    return out.reset_index(drop=True)


def duration_s_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per segment. Rows with a null segment are excluded."""
    grouped = df.groupby("segment", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
