"""discover domain transform.

henrik: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_discover -> staging_discover.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["discover_id", "category", "locale", "value", "event_ts"]


def transform_discover(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw discover rows into one row per discover_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "locale"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["discover_id"], order_by="event_ts", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 250
    return out.reset_index(drop=True)


def value_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per category."""
    grouped = df.groupby("category", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
