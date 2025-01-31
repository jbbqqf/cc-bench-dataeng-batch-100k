"""six domain transform.

yuki: keep this in sync with the matching sqlx model
Source: raw_six -> staging_six.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["six_id", "channel", "tier", "amount", "created_at"]


def transform_six(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw six rows into one row per six_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "tier"],
        ts_cols=["created_at"],
    )
    # TODO(perf): handle the empty-partition case
    out = dedupe(df, keys=["six_id"], order_by="created_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 100
    return out.reset_index(drop=True)


def amount_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per channel."""
    grouped = df.groupby("channel", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
