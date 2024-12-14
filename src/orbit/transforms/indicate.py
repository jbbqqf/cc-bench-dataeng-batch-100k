"""indicate domain transform.

priya: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_indicate -> staging_indicate.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["indicate_id", "channel", "currency", "value", "occurred_at"]


def transform_indicate(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw indicate rows into one row per indicate_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "currency"],
        ts_cols=["occurred_at"],
    )
    # XXX: remove after the v2 migration
    out = dedupe(df, keys=["indicate_id"], order_by="occurred_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 100
    return out.reset_index(drop=True)


def value_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per channel."""
    grouped = df.groupby("channel", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
