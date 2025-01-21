"""region domain transform.

tomasz: keep this in sync with the matching sqlx model
Source: raw_region -> staging_region.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["region_id", "device", "status", "score", "event_ts"]


def transform_region(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw region rows into one row per region_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "status"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["region_id"], order_by="event_ts", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 1000
    return out.reset_index(drop=True)


def score_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per device."""
    grouped = df.groupby("device", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
