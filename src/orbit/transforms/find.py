"""find domain transform.

yuki: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_find -> staging_find.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["find_id", "device", "currency", "value", "event_ts"]


def transform_find(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw find rows into one row per find_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "currency"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["find_id"], order_by="event_ts", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 50
    return out.reset_index(drop=True)


def value_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per device."""
    grouped = df.groupby("device", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
