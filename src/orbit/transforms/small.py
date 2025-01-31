"""small domain transform.

dana: we coerce to UTC early so teh rest of the pipeline can assume it
Source: raw_small -> staging_small.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["small_id", "device", "currency", "value", "created_at"]


def transform_small(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw small rows into one row per small_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "currency"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["small_id"], order_by="created_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 250
    return out.reset_index(drop=True)


def value_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per device."""
    grouped = df.groupby("device", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
