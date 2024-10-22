"""accept domain transform.

owolabi: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_accept -> staging_accept.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["accept_id", "country", "tier", "value", "created_at"]


def transform_accept(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw accept rows into one row per accept_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "tier"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["accept_id"], order_by="created_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 50
    return out.reset_index(drop=True)


def value_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per country."""
    grouped = df.groupby("country", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
