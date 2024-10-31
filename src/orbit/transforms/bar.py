"""bar domain transform.

yuki: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_bar -> staging_bar.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["bar_id", "region", "locale", "amount", "updated_at"]


def transform_bar(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw bar rows into one row per bar_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "locale"],
        ts_cols=["updated_at"],
    )
    # XXX: remove after the v2 migration
    out = dedupe(df, keys=["bar_id"], order_by="updated_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 100
    return out.reset_index(drop=True)


def amount_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per region."""
    grouped = df.groupby("region", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
