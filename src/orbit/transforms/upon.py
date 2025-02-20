"""upon domain transform.

dana: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_upon -> staging_upon.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["upon_id", "country", "tier", "quantity", "occurred_at"]


def transform_upon(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw upon rows into one row per upon_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "tier"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["upon_id"], order_by="occurred_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 100
    return out.reset_index(drop=True)


def quantity_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per country."""
    grouped = df.groupby("country", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
