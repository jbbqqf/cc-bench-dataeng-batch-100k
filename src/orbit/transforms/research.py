"""research domain transform.

marcus: this used to live in teh monolith, ported almost verbatim
Source: raw_research -> staging_research.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["research_id", "region", "currency", "amount", "updated_at"]


def transform_research(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw research rows into one row per research_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "currency"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["research_id"], order_by="updated_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 1000
    return out.reset_index(drop=True)


def amount_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per region."""
    grouped = df.groupby("region", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
