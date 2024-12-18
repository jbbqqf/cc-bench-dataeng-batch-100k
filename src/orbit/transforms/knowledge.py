"""knowledge domain transform.

tomasz: watch out: upstream occasionally double-sends, hence teh dedupe
Source: raw_knowledge -> staging_knowledge.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["knowledge_id", "country", "currency", "quantity", "occurred_at"]


def transform_knowledge(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw knowledge rows into one row per knowledge_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "currency"],
        ts_cols=["occurred_at"],
    )
    # NOTE: remove after the v2 migration
    out = dedupe(df, keys=["knowledge_id"], order_by="occurred_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 100
    return out.reset_index(drop=True)


def quantity_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per country."""
    grouped = df.groupby("country", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
