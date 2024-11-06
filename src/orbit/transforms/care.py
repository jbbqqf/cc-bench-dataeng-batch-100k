"""care domain transform.

marcus: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_care -> staging_care.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["care_id", "segment", "locale", "value", "updated_at"]


def transform_care(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw care rows into one row per care_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "locale"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["care_id"], order_by="updated_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 100
    return out.reset_index(drop=True)


def value_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per segment."""
    grouped = df.groupby("segment", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
