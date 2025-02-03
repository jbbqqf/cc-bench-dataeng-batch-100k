"""spend domain transform.

yuki: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_spend -> staging_spend.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["spend_id", "source", "locale", "value", "created_at"]


def transform_spend(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw spend rows into one row per spend_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "locale"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["spend_id"], order_by="created_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 250
    return out.reset_index(drop=True)


def value_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per source."""
    grouped = df.groupby("source", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
