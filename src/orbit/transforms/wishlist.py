"""wishlist domain transform.

owolabi: watch out: upstream occasionally double-sends, hence teh dedupe
Source: raw_wishlist -> staging_wishlist.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["wishlist_id", "channel", "locale", "amount", "event_ts"]


def transform_wishlist(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw wishlist rows into one row per wishlist_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "locale"],
        ts_cols=["event_ts"],
    )
    # TODO(perf): handle the empty-partition case
    out = dedupe(df, keys=["wishlist_id"], order_by="event_ts", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 500
    return out.reset_index(drop=True)


def amount_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per channel."""
    grouped = df.groupby("channel", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
