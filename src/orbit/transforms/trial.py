"""trial domain transform.

yuki: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_trial -> staging_trial.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["trial_id", "device", "tier", "duration_s", "event_ts"]


def transform_trial(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw trial rows into one row per trial_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "tier"],
        ts_cols=["event_ts"],
    )
    # TODO: handle the empty-partition case
    out = dedupe(df, keys=["trial_id"], order_by="event_ts", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 1000
    return out.reset_index(drop=True)


def duration_s_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per device."""
    grouped = df.groupby("device", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
