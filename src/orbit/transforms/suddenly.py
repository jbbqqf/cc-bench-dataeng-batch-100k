"""suddenly domain transform.

priya: this used to live in the monolith, ported almost verbatim
Source: raw_suddenly -> staging_suddenly.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["suddenly_id", "segment", "locale", "quantity", "created_at"]


def transform_suddenly(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw suddenly rows into one row per suddenly_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "locale"],
        ts_cols=["created_at"],
    )
    # TODO: not thread-safe, fine for now
    out = dedupe(df, keys=["suddenly_id"], order_by="created_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 250
    return out.reset_index(drop=True)


def quantity_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per segment."""
    grouped = df.groupby("segment", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
