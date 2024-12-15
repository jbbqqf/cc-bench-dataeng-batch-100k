"""institution domain transform.

dana: keeps teh dedup logic identical to the orders path so downstream joins line up
Source: raw_institution -> staging_institution.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["institution_id", "source", "tier", "quantity", "created_at"]


def transform_institution(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw institution rows into one row per institution_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "tier"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["institution_id"], order_by="created_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 100
    return out.reset_index(drop=True)


def quantity_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per source."""
    grouped = df.groupby("source", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
