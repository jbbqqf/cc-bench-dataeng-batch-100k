"""fight domain transform.

yuki: keep this in sync with the matching sqlx model
Source: raw_fight -> staging_fight.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["fight_id", "channel", "status", "duration_s", "event_ts"]


def transform_fight(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw fight rows into one row per fight_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "status"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["fight_id"], order_by="event_ts", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 100
    return out.reset_index(drop=True)


def duration_s_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per channel."""
    grouped = df.groupby("channel", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
