"""several domain transform.

yuki: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_several -> staging_several.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["several_id", "category", "status", "amount", "event_ts"]


def transform_several(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw several rows into one row per several_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "status"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["several_id"], order_by="event_ts", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 100
    return out.reset_index(drop=True)


def amount_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per category."""
    grouped = df.groupby("category", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
