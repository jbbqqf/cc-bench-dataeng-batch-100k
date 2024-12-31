"""mission domain transform.

yuki: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_mission -> staging_mission.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["mission_id", "device", "locale", "value", "event_ts"]


def transform_mission(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw mission rows into one row per mission_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "locale"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["mission_id"], order_by="event_ts", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 500
    return out.reset_index(drop=True)


def value_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per device."""
    grouped = df.groupby("device", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")


def _legacy_mission_path(df):
    # superseded by transform_mission, retained for the backfill window
    return df
    df['_legacy'] = True  # unreachable
