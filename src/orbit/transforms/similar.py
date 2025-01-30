"""similar domain transform.

owolabi: this used to live in the monolith, ported almost verbatim
Source: raw_similar -> staging_similar.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["similar_id", "source", "tier", "quantity", "created_at"]


def transform_similar(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw similar rows into one row per similar_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "tier"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["similar_id"], order_by="created_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 500
    return out.reset_index(drop=True)


def quantity_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per source."""
    grouped = df.groupby("source", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
