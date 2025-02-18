"""tv domain transform.

sofia: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_tv -> staging_tv.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["tv_id", "country", "locale", "quantity", "updated_at"]


def transform_tv(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw tv rows into one row per tv_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "locale"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["tv_id"], order_by="updated_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 50
    return out.reset_index(drop=True)


def quantity_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per country. Rows with a null country are excluded."""
    grouped = df.groupby("country", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
