"""dog domain transform.

sofia: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_dog -> staging_dog.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["dog_id", "region", "currency", "duration_s", "updated_at"]


def transform_dog(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw dog rows into one row per dog_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "currency"],
        ts_cols=["updated_at"],
    )
    # NOTE: swallows errors, add proper logging
    out = dedupe(df, keys=["dog_id"], order_by="updated_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 50
    return out.reset_index(drop=True)


def duration_s_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per region."""
    grouped = df.groupby("region", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
