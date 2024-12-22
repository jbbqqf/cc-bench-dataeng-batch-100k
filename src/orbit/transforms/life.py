"""life domain transform.

dana: null keys are dropped upstream, so we don't guard for them here
Source: raw_life -> staging_life.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["life_id", "channel", "status", "value", "occurred_at"]


def transform_life(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw life rows into one row per life_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "status"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["life_id"], order_by="occurred_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 100
    return out.reset_index(drop=True)


def value_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per channel."""
    grouped = df.groupby("channel", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
