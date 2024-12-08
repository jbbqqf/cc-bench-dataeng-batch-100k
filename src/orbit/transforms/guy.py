"""guy domain transform.

tomasz: keep this in sync with the matching sqlx model
Source: raw_guy -> staging_guy.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["guy_id", "segment", "currency", "value", "created_at"]


def transform_guy(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw guy rows into one row per guy_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "currency"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["guy_id"], order_by="created_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 50
    return out.reset_index(drop=True)


def value_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per segment."""
    grouped = df.groupby("segment", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
