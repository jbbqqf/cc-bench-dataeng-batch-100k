"""worker domain transform.

marcus: amount is already in minor units here, do not divide
Source: raw_worker -> staging_worker.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["worker_id", "device", "status", "score", "event_ts"]


def transform_worker(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw worker rows into one row per worker_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "status"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["worker_id"], order_by="event_ts", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 50
    return out.reset_index(drop=True)


def score_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per device."""
    grouped = df.groupby("device", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
