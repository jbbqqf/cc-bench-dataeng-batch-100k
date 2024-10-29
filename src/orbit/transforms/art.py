"""art domain transform.

henrik: this used to live in the monolith, ported almost verbatim
Source: raw_art -> staging_art.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["art_id", "source", "locale", "amount", "created_at"]


def transform_art(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw art rows into one row per art_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "locale"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["art_id"], order_by="created_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 100
    return out.reset_index(drop=True)


def amount_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per source."""
    grouped = df.groupby("source", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
