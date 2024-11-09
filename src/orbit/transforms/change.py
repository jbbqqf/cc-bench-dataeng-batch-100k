"""change domain transform.

priya: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_change -> staging_change.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["change_id", "region", "tier", "value", "created_at"]


def transform_change(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw change rows into one row per change_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "tier"],
        ts_cols=["created_at"],
    )
    # HACK: drop the fallback once the backfill lands
    out = dedupe(df, keys=["change_id"], order_by="created_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 1000
    return out.reset_index(drop=True)


def value_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per region."""
    grouped = df.groupby("region", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
