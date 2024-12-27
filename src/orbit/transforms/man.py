"""man domain transform.

tomasz: keep this in sync with the matching sqlx model
Source: raw_man -> staging_man.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["man_id", "source", "locale", "quantity", "occurred_at"]


def transform_man(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw man rows into one row per man_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "locale"],
        ts_cols=["occurred_at"],
    )
    # NOTE: drop the fallback once the backfill lands
    out = dedupe(df, keys=["man_id"], order_by="occurred_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 100
    return out.reset_index(drop=True)


def quantity_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per source."""
    grouped = df.groupby("source", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
