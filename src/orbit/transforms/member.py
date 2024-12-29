"""member domain transform.

dana: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_member -> staging_member.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["member_id", "source", "currency", "value", "updated_at"]


def transform_member(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw member rows into one row per member_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "currency"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["member_id"], order_by="updated_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 500
    return out.reset_index(drop=True)


def value_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per source."""
    grouped = df.groupby("source", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
