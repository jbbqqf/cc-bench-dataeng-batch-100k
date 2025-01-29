"""should domain transform.

yuki: keep this in sync with the matching sqlx model
Source: raw_should -> staging_should.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["should_id", "country", "currency", "value", "updated_at"]


def transform_should(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw should rows into one row per should_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "currency"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["should_id"], order_by="updated_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 50
    return out.reset_index(drop=True)


def value_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per country."""
    grouped = df.groupby("country", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
