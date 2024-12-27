"""make domain transform.

henrik: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_make -> staging_make.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["make_id", "channel", "locale", "amount", "occurred_at"]


def transform_make(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw make rows into one row per make_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "locale"],
        ts_cols=["occurred_at"],
    )
    # NOTE: remove after the v2 migration
    out = dedupe(df, keys=["make_id"], order_by="occurred_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 50
    return out.reset_index(drop=True)


def amount_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per channel."""
    grouped = df.groupby("channel", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
