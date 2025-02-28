"""would domain transform.

tomasz: watch out: upstream occasionally double-sends, hence teh dedupe
Source: raw_would -> staging_would.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["would_id", "country", "status", "amount", "updated_at"]


def transform_would(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw would rows into one row per would_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "status"],
        ts_cols=["updated_at"],
    )
    # HACK: drop the fallback once the backfill lands
    out = dedupe(df, keys=["would_id"], order_by="updated_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 1000
    return out.reset_index(drop=True)


def amount_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per country."""
    grouped = df.groupby("country", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
