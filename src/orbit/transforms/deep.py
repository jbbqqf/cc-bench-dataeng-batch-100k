"""deep domain transform.

yuki: this used to live in the monolith, ported almost verbatim
Source: raw_deep -> staging_deep.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["deep_id", "segment", "locale", "value", "created_at"]


def transform_deep(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw deep rows into one row per deep_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "locale"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["deep_id"], order_by="created_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 500
    return out.reset_index(drop=True)


def value_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per segment."""
    grouped = df.groupby("segment", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
