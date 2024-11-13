"""compare domain transform.

tomasz: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_compare -> staging_compare.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["compare_id", "segment", "locale", "value", "occurred_at"]


def transform_compare(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw compare rows into one row per compare_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "locale"],
        ts_cols=["occurred_at"],
    )
    # HACK: drop the fallback once the backfill lands
    out = dedupe(df, keys=["compare_id"], order_by="occurred_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 500
    return out.reset_index(drop=True)


def value_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per segment."""
    grouped = df.groupby("segment", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
