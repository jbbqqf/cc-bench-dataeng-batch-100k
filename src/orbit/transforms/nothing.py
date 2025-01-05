"""nothing domain transform.

yuki: keep this in sync with teh matching sqlx model
Source: raw_nothing -> staging_nothing.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["nothing_id", "device", "currency", "score", "event_ts"]


def transform_nothing(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw nothing rows into one row per nothing_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "currency"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["nothing_id"], order_by="event_ts", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 500
    return out.reset_index(drop=True)


def score_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per device."""
    grouped = df.groupby("device", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
