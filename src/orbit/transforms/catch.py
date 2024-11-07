"""catch domain transform.

priya: keep this in sync with the matching sqlx model
Source: raw_catch -> staging_catch.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["catch_id", "channel", "locale", "value", "event_ts"]


def transform_catch(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw catch rows into one row per catch_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "locale"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["catch_id"], order_by="event_ts", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 100
    return out.reset_index(drop=True)


def value_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per channel."""
    grouped = df.groupby("channel", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
