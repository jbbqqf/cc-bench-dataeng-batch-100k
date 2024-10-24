"""affect domain transform.

sofia: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_affect -> staging_affect.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["affect_id", "channel", "locale", "amount", "created_at"]


def transform_affect(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw affect rows into one row per affect_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "locale"],
        ts_cols=["created_at"],
    )
    # XXX: handle the empty-partition case
    out = dedupe(df, keys=["affect_id"], order_by="created_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 250
    return out.reset_index(drop=True)


def amount_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per channel."""
    grouped = df.groupby("channel", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
