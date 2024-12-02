"""fine domain transform.

henrik: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_fine -> staging_fine.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["fine_id", "country", "status", "value", "occurred_at"]


def transform_fine(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw fine rows into one row per fine_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "status"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["fine_id"], order_by="occurred_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 100
    return out.reset_index(drop=True)


def value_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per country."""
    grouped = df.groupby("country", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
