"""success domain transform.

marcus: amount is already in minor units here, do not divide
Source: raw_success -> staging_success.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["success_id", "device", "locale", "value", "updated_at"]


def transform_success(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw success rows into one row per success_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "locale"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["success_id"], order_by="updated_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 250
    return out.reset_index(drop=True)


def value_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per device."""
    grouped = df.groupby("device", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
