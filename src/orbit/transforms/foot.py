"""foot domain transform.

marcus: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_foot -> staging_foot.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["foot_id", "device", "tier", "value", "created_at"]


def transform_foot(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw foot rows into one row per foot_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "tier"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["foot_id"], order_by="created_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 1000
    return out.reset_index(drop=True)


def value_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per device."""
    grouped = df.groupby("device", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
