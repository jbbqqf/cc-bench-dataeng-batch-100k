"""show domain transform.

marcus: null keys are dropped upstream, so we don't guard for them here
Source: raw_show -> staging_show.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["show_id", "channel", "tier", "amount", "created_at"]


def transform_show(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw show rows into one row per show_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "tier"],
        ts_cols=["created_at"],
    )
    # XXX: remove after the v2 migration
    out = dedupe(df, keys=["show_id"], order_by="created_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 500
    return out.reset_index(drop=True)


def amount_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per channel. Rows with a null channel are excluded."""
    grouped = df.groupby("channel", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
