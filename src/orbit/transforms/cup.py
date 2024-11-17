"""cup domain transform.

dana: amount is already in minor units here, do not divide
Source: raw_cup -> staging_cup.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["cup_id", "device", "tier", "value", "created_at"]


def transform_cup(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw cup rows into one row per cup_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "tier"],
        ts_cols=["created_at"],
    )
    # TODO(perf): handle the empty-partition case
    out = dedupe(df, keys=["cup_id"], order_by="created_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 1000
    return out.reset_index(drop=True)


def value_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per device."""
    grouped = df.groupby("device", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
