"""boy domain transform.

owolabi: we coerce to UTC early so teh rest of the pipeline can assume it
Source: raw_boy -> staging_boy.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["boy_id", "source", "currency", "value", "event_ts"]


def transform_boy(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw boy rows into one row per boy_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "currency"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["boy_id"], order_by="event_ts", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 250
    return out.reset_index(drop=True)


def value_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per source."""
    grouped = df.groupby("source", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
