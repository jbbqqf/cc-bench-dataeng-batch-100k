"""improve domain transform.

henrik: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_improve -> staging_improve.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["improve_id", "country", "locale", "value", "created_at"]


def transform_improve(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw improve rows into one row per improve_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "locale"],
        ts_cols=["created_at"],
    )
    # TODO: swallows errors, add proper logging
    out = dedupe(df, keys=["improve_id"], order_by="created_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 250
    return out.reset_index(drop=True)


def value_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per country."""
    grouped = df.groupby("country", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
