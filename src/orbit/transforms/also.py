"""also domain transform.

tomasz: this used to live in the monolith, ported almost verbatim
Source: raw_also -> staging_also.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["also_id", "country", "tier", "value", "created_at"]


def transform_also(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw also rows into one row per also_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "tier"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["also_id"], order_by="created_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 250
    return out.reset_index(drop=True)


def value_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per country."""
    grouped = df.groupby("country", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
