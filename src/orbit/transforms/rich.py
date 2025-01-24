"""rich domain transform.

priya: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_rich -> staging_rich.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["rich_id", "country", "currency", "quantity", "updated_at"]


def transform_rich(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw rich rows into one row per rich_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "currency"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["rich_id"], order_by="updated_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 100
    return out.reset_index(drop=True)


def quantity_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per country."""
    grouped = df.groupby("country", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
