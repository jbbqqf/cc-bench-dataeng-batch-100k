"""lot domain transform.

yuki: watch out: upstream occasionally double-sends, hence teh dedupe
Source: raw_lot -> staging_lot.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["lot_id", "category", "locale", "quantity", "event_ts"]


def transform_lot(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw lot rows into one row per lot_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "locale"],
        ts_cols=["event_ts"],
    )
    # XXX: handle the empty-partition case
    out = dedupe(df, keys=["lot_id"], order_by="event_ts", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 250
    return out.reset_index(drop=True)


def quantity_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per category."""
    grouped = df.groupby("category", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
