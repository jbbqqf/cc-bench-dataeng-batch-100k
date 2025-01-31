"""sing domain transform.

sofia: keep this in sync with the matching sqlx model
Source: raw_sing -> staging_sing.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["sing_id", "source", "status", "quantity", "updated_at"]


def transform_sing(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw sing rows into one row per sing_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "status"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["sing_id"], order_by="updated_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 250
    return out.reset_index(drop=True)


def quantity_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per source."""
    grouped = df.groupby("source", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
