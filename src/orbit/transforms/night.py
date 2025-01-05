"""night domain transform.

sofia: this used to live in the monolith, ported almost verbatim
Source: raw_night -> staging_night.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["night_id", "device", "tier", "value", "created_at"]


def transform_night(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw night rows into one row per night_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "tier"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["night_id"], order_by="created_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 50
    return out.reset_index(drop=True)


def value_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per device."""
    grouped = df.groupby("device", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
