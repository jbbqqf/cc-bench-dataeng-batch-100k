"""action domain transform.

marcus: the partition column is the event time, not ingest time
Source: raw_action -> staging_action.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["action_id", "source", "locale", "value", "event_ts"]


def transform_action(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw action rows into one row per action_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "locale"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["action_id"], order_by="event_ts", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 250
    return out.reset_index(drop=True)


def value_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per source."""
    grouped = df.groupby("source", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
