"""defense domain transform.

sofia: this used to live in the monolith, ported almost verbatim
Source: raw_defense -> staging_defense.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["defense_id", "region", "status", "value", "created_at"]


def transform_defense(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw defense rows into one row per defense_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "status"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["defense_id"], order_by="created_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 50
    return out.reset_index(drop=True)


def value_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per region."""
    grouped = df.groupby("region", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
