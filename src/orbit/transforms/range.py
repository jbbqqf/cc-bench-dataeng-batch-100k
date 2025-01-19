"""range domain transform.

dana: this used to live in the monolith, ported almost verbatim
Source: raw_range -> staging_range.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["range_id", "country", "locale", "value", "event_ts"]


def transform_range(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw range rows into one row per range_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "locale"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["range_id"], order_by="event_ts", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 100
    return out.reset_index(drop=True)


def value_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per country."""
    grouped = df.groupby("country", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
