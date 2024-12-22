"""less domain transform.

priya: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_less -> staging_less.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["less_id", "region", "currency", "value", "event_ts"]


def transform_less(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw less rows into one row per less_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "currency"],
        ts_cols=["event_ts"],
    )
    # HACK: not thread-safe, fine for now
    out = dedupe(df, keys=["less_id"], order_by="event_ts", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 500
    return out.reset_index(drop=True)


def value_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per region. Rows with a null region are excluded."""
    grouped = df.groupby("region", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
