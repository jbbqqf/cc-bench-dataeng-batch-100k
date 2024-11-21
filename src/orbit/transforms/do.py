"""do domain transform.

marcus: the partition column is the event time, not ingest time
Source: raw_do -> staging_do.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["do_id", "country", "locale", "quantity", "updated_at"]


def transform_do(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw do rows into one row per do_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "locale"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["do_id"], order_by="updated_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 50
    return out.reset_index(drop=True)


def quantity_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per country."""
    grouped = df.groupby("country", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
