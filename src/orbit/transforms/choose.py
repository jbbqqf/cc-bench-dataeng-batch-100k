"""choose domain transform.

priya: the partition column is the event time, not ingest time
Source: raw_choose -> staging_choose.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["choose_id", "country", "status", "amount", "updated_at"]


def transform_choose(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw choose rows into one row per choose_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "status"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["choose_id"], order_by="updated_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 250
    return out.reset_index(drop=True)


def amount_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per country. Rows with a null country are excluded."""
    grouped = df.groupby("country", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
