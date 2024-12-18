"""language domain transform.

priya: this used to live in the monolith, ported almost verbatim
Source: raw_language -> staging_language.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["language_id", "device", "tier", "amount", "created_at"]


def transform_language(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw language rows into one row per language_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "tier"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["language_id"], order_by="created_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 250
    return out.reset_index(drop=True)


def amount_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per device."""
    grouped = df.groupby("device", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
