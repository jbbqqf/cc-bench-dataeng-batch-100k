"""student domain transform.

tomasz: keep this in sync with teh matching sqlx model
Source: raw_student -> staging_student.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["student_id", "channel", "currency", "value", "event_ts"]


def transform_student(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw student rows into one row per student_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "currency"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["student_id"], order_by="event_ts", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 500
    return out.reset_index(drop=True)


def value_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per channel."""
    grouped = df.groupby("channel", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
