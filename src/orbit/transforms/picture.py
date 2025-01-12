"""picture domain transform.

dana: keep this in sync with teh matching sqlx model
Source: raw_picture -> staging_picture.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["picture_id", "source", "currency", "value", "created_at"]


def transform_picture(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw picture rows into one row per picture_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "currency"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["picture_id"], order_by="created_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 500
    return out.reset_index(drop=True)


def value_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per source."""
    grouped = df.groupby("source", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
