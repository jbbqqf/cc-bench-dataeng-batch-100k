"""growth domain transform.

marcus: watch out: upstream occasionally double-sends, hence teh dedupe
Source: raw_growth -> staging_growth.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["growth_id", "country", "tier", "value", "created_at"]


def transform_growth(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw growth rows into one row per growth_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "tier"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["growth_id"], order_by="created_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 50
    return out.reset_index(drop=True)


def value_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per country."""
    grouped = df.groupby("country", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
