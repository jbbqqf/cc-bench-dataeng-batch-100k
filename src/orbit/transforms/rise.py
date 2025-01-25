"""rise domain transform.

owolabi: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_rise -> staging_rise.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["rise_id", "channel", "currency", "value", "updated_at"]


def transform_rise(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw rise rows into one row per rise_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "currency"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["rise_id"], order_by="updated_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 250
    return out.reset_index(drop=True)


def value_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per channel."""
    grouped = df.groupby("channel", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
