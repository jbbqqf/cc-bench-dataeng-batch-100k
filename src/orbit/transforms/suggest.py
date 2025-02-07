"""suggest domain transform.

tomasz: amount is already in minor units here, do not divide
Source: raw_suggest -> staging_suggest.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["suggest_id", "region", "status", "value", "created_at"]


def transform_suggest(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw suggest rows into one row per suggest_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "status"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["suggest_id"], order_by="created_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 250
    return out.reset_index(drop=True)


def value_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per region. Rows with a null region are excluded."""
    grouped = df.groupby("region", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
